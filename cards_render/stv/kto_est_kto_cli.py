#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""card:kto_est_kto — обёртка для облачного рендера карточек (режим cli render_cards.py; 23.12.2026, его слово «в бой сегодня»).
    python3 kto_est_kto_cli.py cfg.json out.mp4
cfg = {"spec": {...как spec.json...}, "kwargs": {"lica": [фото...], "kto": [...], ...}} — фото берём из kwargs.lica
(их пути card_put уже переписал на cards/photo/…). Карта: geoBoundaries ADM1 по API (прямая raw-ссылка отдаёт пустое),
нет сети — карта пропускается, карточка рисуется без неё. Кадры — render.py рядом, mp4 без звука + .sfx.json с событиями
(accent/label — их подмешает штатный build_sfx_track). Шрифты: Roboto/DejaVu системные, иначе шрифты посылки (KTO_FONTS).
"""
import glob, json, os, shutil, subprocess, sys, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def resolve(p, cfg_dir):
    if not p:
        return None
    for c in (p, os.path.join(cfg_dir, p), os.path.join(cfg_dir, "..", p), os.path.join(os.getcwd(), p)):
        if os.path.isfile(c):
            return os.path.abspath(c)
    return None


def geojson(iso3, dst):
    try:
        api = "https://www.geoboundaries.org/api/current/gbOpen/%s/ADM1/" % iso3
        meta = json.load(urllib.request.urlopen(api, timeout=25))
        url = meta.get("gjDownloadURL")
        if not url:
            return None
        data = urllib.request.urlopen(url, timeout=60).read()
        json.loads(data)   # проверка, что это json, а не пустышка
        open(dst, "wb").write(data)
        return dst
    except Exception as e:
        print("карта областей не скачалась (%s) — рисую без карты" % e, file=sys.stderr)
        return None


def main():
    cfgp, out = sys.argv[1], sys.argv[2]
    cfg = json.load(open(cfgp, encoding="utf-8"))
    spec = dict(cfg.get("spec") or {})
    kw = cfg.get("kwargs") or {}
    cfg_dir = os.path.dirname(os.path.abspath(cfgp))
    lica = [resolve(p, cfg_dir) for p in (kw.get("lica") or [])]
    persons = spec.get("persons") or []
    for i, p in enumerate(persons):
        p["photo"] = lica[i] if i < len(lica) else None
    spec["persons"] = persons[:5]
    dur = float(spec.get("dur") or cfg.get("seconds") or 12)
    spec["dur"] = dur
    if spec.get("emblem"):
        spec["emblem"] = resolve(spec["emblem"], cfg_dir)
        if not spec["emblem"]:
            spec.pop("emblem")
    # ОКНО КАРТЫ ПОД ТОЧКИ (23.12: Харьков выпадал за правый край при окне прототипа 22°..36°): если точки заданы и
    # окно не задано руками, подгоняем левый край/низ/масштаб так, чтобы все точки влезли в правый нижний квадрант.
    pins = spec.get("pins") or []
    if pins and not any(k in spec for k in ("lon0", "lat0", "map_scale")):
        # геометрия прототипа: сетка 1280×720, низ карты map_y1=1145 лежит НИЖЕ кадра — видна только северная полоса;
        # поэтому lat0 ставим так, чтобы самая южная точка легла на y≈690 сетки, а самая северная не поднялась выше y≈480
        lons = [float(p["lon"]) for p in pins]; lats = [float(p["lat"]) for p in pins]
        lon0, lon1 = min(lons) - 1.0, max(lons) + 1.6
        ks = min(53.0, 700.0 / max(3.0, lon1 - lon0), 665.0 * 0.64 / max(1.5, (max(lats) - min(lats)) + 0.5))
        lat0 = min(lats) - 455.0 * 0.64 / ks
        spec["lon0"], spec["lat0"], spec["map_scale"] = round(lon0, 2), round(lat0, 2), round(ks, 1)
    tmp = tempfile.mkdtemp(prefix="kto_")
    sp = os.path.join(tmp, "spec.json"); json.dump(spec, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # карта-подложка: для Украины — границы областей из комплекта (без сети), иначе geoBoundaries по API
    iso = str(spec.get("country", "UKR")).upper()
    bundled = os.path.join(HERE, "%s_adm1.geojson" % iso.lower())
    gj = bundled if os.path.isfile(bundled) else geojson(iso, os.path.join(tmp, "adm1.geojson"))
    frames = os.path.join(tmp, "frames"); os.makedirs(frames)
    fonts = [d for d in (os.environ.get("KTO_FONTS", ""), os.path.join(HERE, "fonts"), os.path.join(cfg_dir, "..", "fonts"),
                         os.path.join(os.getcwd(), "fonts"), os.path.join(os.getcwd(), "cards_render", "fonts")) if d and os.path.isdir(d)]
    env = dict(os.environ, KTO_FONTS=":".join(fonts))
    cmd = ["python3", os.path.join(HERE, "render.py"), "--spec", sp, "--out", frames] + (["--geojson", gj] if gj else [])
    r = subprocess.run(cmd, capture_output=True, text=True, env=env)
    n = len(glob.glob(os.path.join(frames, "f_*.png")))
    if r.returncode != 0 or n == 0:
        print("render.py: rc=%d, кадров %d\n%s" % (r.returncode, n, (r.stderr or r.stdout)[-600:]), file=sys.stderr)
        shutil.rmtree(tmp, ignore_errors=True); return 2
    r2 = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "25", "-i", os.path.join(frames, "f_%04d.png"),
                         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out],
                        capture_output=True, text=True)
    if r2.returncode != 0 or not os.path.exists(out):
        print("ffmpeg: " + (r2.stderr or "")[-400:], file=sys.stderr); shutil.rmtree(tmp, ignore_errors=True); return 3
    # звуковые события в формате style_cards (accent = whoosh, label = pop): карта, заголовок, каждая плитка, финальный наезд
    ev = [{"at": 0.3, "role": "accent"}, {"at": 1.4, "role": "label"}]
    ev += [{"at": round(2.3 + 0.4 * i, 2), "role": "label"} for i in range(len(spec["persons"]))]
    ev.append({"at": round(max(0.5, dur - 1.8), 2), "role": "accent"})
    json.dump(ev, open(out.rsplit(".", 1)[0] + ".sfx.json", "w", encoding="utf-8"), ensure_ascii=False)
    # постер для дашборда — середина клипа
    try:
        mid = sorted(glob.glob(os.path.join(frames, "f_*.png")))[n // 2]
        shutil.copy2(mid, out.rsplit(".", 1)[0] + ".jpg") if mid.endswith(".jpg") else subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-y", "-i", mid, out.rsplit(".", 1)[0] + ".jpg"], capture_output=True)
    except Exception:
        pass
    shutil.rmtree(tmp, ignore_errors=True)
    print("kto_est_kto: %d кадров, %.1f с, карта %s, персон %d" % (n, dur, "есть" if gj else "нет", len(spec["persons"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
