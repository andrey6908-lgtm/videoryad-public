#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья А — КАРТЫ (10). Чистый PIL, интерфейс fx-proba."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io,
                        text_fit, plate, rgba, over, Okno, draw_country, glow_line, title, kicker, polys)

def base(ok, countries=("Ukraine", "Russia", "Belarus", "Poland", "Moldova", "Romania", "Hungary", "Slovakia"), hot=None):
    im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    for a in countries: draw_country(lay, ok, a, (30, 32, 38, 255), (50, 52, 60, 255), 1)
    if hot: draw_country(lay, ok, hot, (44, 46, 54, 255), (90, 92, 100, 255), 2)
    return over(im, lay)

def ring(im, x, y, t, t0=0.6, col=RED, n=3, rmax=90):
    for i in range(n):
        ph = ((t - t0) / 1.4 + i / n) % 1.0
        if t > t0:
            r = 16 + rmax * ph; a = int(210 * (1 - ph)); l = rgba(); ImageDraw.Draw(l).ellipse([x - r, y - r, x + r, y + r], outline=col + (a,), width=4); im = over(im, l)
    return im

# 1. линия фронта по датам
def k_front_sdvig(t, T):
    ok = Okno(36.2, 39.2, 47.6, 49.4); im = base(ok, hot="Ukraine"); d = ImageDraw.Draw(im)
    lines = {"ОКТЯБРЬ": [(37.1, 49.3), (37.3, 48.9), (37.45, 48.6), (37.7, 48.3), (37.9, 47.9), (37.8, 47.6)],
             "ДЕКАБРЬ": [(37.1, 49.3), (37.35, 48.9), (37.55, 48.62), (37.9, 48.35), (38.05, 47.95), (37.95, 47.6)]}
    k = ease_io(seg(t, 1.4, 3.4)); pts = []
    for (a, b) in zip(lines["ОКТЯБРЬ"], lines["ДЕКАБРЬ"]):
        pts.append(ok.xy(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
    old = [ok.xy(*p) for p in lines["ОКТЯБРЬ"]]
    l = rgba(); ImageDraw.Draw(l).line(old, fill=GREY + (160,), width=4, joint="curve"); im = over(im, l)
    l = rgba(); glow_line(l, pts, RED, 8); im = over(im, l); d = ImageDraw.Draw(im)
    for nm, lo, la in (("СЛАВЯНСК", 37.62, 48.85), ("КРАМАТОРСК", 37.58, 48.72), ("ДРУЖКОВКА", 37.53, 48.62), ("КОНСТАНТИНОВКА", 37.71, 48.53)):
        x, y = ok.xy(lo, la); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=INK); d.text((x - 16, y - 18), nm, font=font(HEAD, 30), fill=INK, anchor="ra")
    lab = "ОКТЯБРЬ" if k < 0.5 else "ДЕКАБРЬ"; d.text((W - MX, H * 0.5), lab, font=font(HEAD, 90), fill=RED if k >= 0.5 else GREY, anchor="rm")
    title(d, "ЛИНИЯ ФРОНТА: ОКТЯБРЬ → ДЕКАБРЬ".replace("→", "—"))
    if t > 3.8: kicker(d, "СЕРАЯ — БЫЛО, КРАСНАЯ — СТАЛО", fill=INK)
    return im

# 2. радиус охвата
def k_radius_ohvata(t, T):
    ok = Okno(27.0, 41.0, 44.0, 53.0); im = base(ok, hot="Ukraine"); d = ImageDraw.Draw(im)
    cx, cy = ok.xy(37.62, 48.85); k = ease_out(seg(t, 0.5, 3.0)); R = 520 * k
    l = rgba(); dl = ImageDraw.Draw(l); dl.ellipse([cx - R, cy - R, cx + R, cy + R], fill=RED + (50,), outline=RED + (230,), width=4); im = over(im, l); d = ImageDraw.Draw(im)
    for nm, lo, la in (("ХАРЬКОВ", 36.23, 49.99), ("ДНЕПР", 35.05, 48.47), ("ЗАПОРОЖЬЕ", 35.14, 47.84), ("ПОЛТАВА", 34.55, 49.59), ("КИЕВ", 30.52, 50.45), ("ОДЕССА", 30.73, 46.48)):
        x, y = ok.xy(lo, la); inside = math.hypot(x - cx, y - cy) <= R; col = RED if inside else GREY
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=col); d.text((x + 14, y - 18), nm, font=font(HEAD, 30), fill=col)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=INK)
    km = int(300 * k); d.text((cx + 20, cy - 70), "%d КМ" % km, font=font(HEAD, 64), fill=INK)
    title(d, "РАДИУС ДОСЯГАЕМОСТИ")
    if t > 3.4: kicker(d, "КРАСНЫЕ ГОРОДА — ВНУТРИ КРУГА", fill=INK)
    return im

# 3. маршрут эвакуации
def k_marshrut_evakuacii(t, T):
    ok = Okno(34.2, 36.2, 47.3, 48.9); im = base(ok, hot="Ukraine"); d = ImageDraw.Draw(im)
    sbor = [("ХОРТИЦКИЙ Р-Н", 35.05, 47.80), ("ШЕВЧЕНКОВСКИЙ Р-Н", 35.20, 47.86), ("ВОКЗАЛ", 35.12, 47.81)]
    road = [ok.xy(35.12, 47.81), ok.xy(35.08, 47.95), ok.xy(35.05, 48.15), ok.xy(35.04, 48.35), ok.xy(35.05, 48.47)]
    for i, (nm, lo, la) in enumerate(sbor):
        kk = ease_out_expo(seg(t, 0.4 + i * 0.4, 0.8 + i * 0.4))
        if kk <= 0: continue
        x, y = ok.xy(lo, la); d.ellipse([x - 12 * kk, y - 12 * kk, x + 12 * kk, y + 12 * kk], fill=GOLD); d.text((x + 18, y - 16), nm, font=font(HEAD, 26), fill=GOLD)
    k = ease_io(seg(t, 1.8, 4.0))
    if k > 0:
        l = rgba(); glow_line(l, road, GOLD, 8, k); im = over(im, l); d = ImageDraw.Draw(im)
        for j in range(5):
            ph = ((t * 0.3) + j / 5) % 1.0
            if ph < k:
                n = ph * (len(road) - 1); i0 = int(n); fr = n - i0; i1 = min(i0 + 1, len(road) - 1)
                x = road[i0][0] + (road[i1][0] - road[i0][0]) * fr; y = road[i0][1] + (road[i1][1] - road[i0][1]) * fr; d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK)
    for nm, lo, la, col in (("ЗАПОРОЖЬЕ", 35.14, 47.84, INK), ("ДНЕПР", 35.05, 48.47, TEAL)):
        x, y = ok.xy(lo, la); d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col); d.text((x + 16, y + 10), nm, font=font(HEAD, 40), fill=col)
    title(d, "ТОЧКИ СБОРА И ОДИН МАРШРУТ")
    if t > 4.2: kicker(d, "АВТОБУСЫ — ОТ ТРЁХ ТОЧЕК К ОДНОЙ ДОРОГЕ НА ДНЕПР", fill=INK)
    return im

# 4. доля страны — силуэт заливается
def k_dolya_strany(t, T):
    ok = Okno(21.0, 41.5, 43.5, 53.5); im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    for a in ("Russia", "Belarus", "Poland", "Moldova", "Romania", "Hungary", "Slovakia", "Turkey"): draw_country(lay, ok, a, (26, 28, 33, 255), (40, 42, 50, 255), 1)
    draw_country(lay, ok, "Ukraine", (40, 42, 50, 255), (110, 112, 120, 255), 2); im = over(im, lay)
    k = ease_out(seg(t, 0.6, 3.2)); dol = 0.19 * k
    mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
    for ringp in polys("Ukraine"):
        pts = [ok.xy(x, y) for x, y in ringp]
        if len(pts) > 2: md.polygon(pts, fill=255)
    bbox = mask.getbbox(); y0, y1 = bbox[1], bbox[3]; cut = y1 - (y1 - y0) * dol
    fill = Image.new("RGBA", (W, H), RED + (210,)); cutm = Image.new("L", (W, H), 0); ImageDraw.Draw(cutm).rectangle([0, cut, W, H], fill=255)
    m2 = Image.composite(mask, Image.new("L", (W, H), 0), cutm); fill.putalpha(Image.eval(m2, lambda p: int(p * 0.85))); im = over(im, fill)
    d = ImageDraw.Draw(im); d.text((W - MX, H * 0.5), ("%.0f %%" % (dol * 100)), font=font(HEAD, 220), fill=INK, anchor="rm")
    d.text((W - MX, H * 0.5 + 130), "ТЕРРИТОРИИ ПОД КОНТРОЛЕМ РФ", font=font(HEAD, 36), fill=GREY, anchor="rm")
    title(d, "ДОЛЯ СТРАНЫ")
    if t > 3.6: kicker(d, "ЦИФРА УСЛОВНАЯ — ПРОТОТИП", fill=GREY)
    return im

# 5. две страны лицом к лицу
def k_dve_strany_cifry(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,))
    okL = Okno(19.0, 42.0, 43.0, 53.5); okR = Okno(26.0, 60.0, 48.0, 70.0)
    half = W // 2
    lay = rgba(); draw_country(lay, okL, "Ukraine", (40, 60, 110, 255), (120, 150, 210, 255), 2); lay = lay.crop((0, 0, half, H))
    im.alpha_composite(lay, (0, 0))
    lay = rgba(); draw_country(lay, okR, "Russia", (110, 40, 40, 255), (200, 90, 90, 255), 2); lay = lay.crop((half, 0, W, H)); im.alpha_composite(lay, (half, 0))
    d = ImageDraw.Draw(im); d.line([(half, MY), (half, H - MY)], fill=(60, 62, 70), width=4)
    k = ease_out(seg(t, 0.5, 3.0))
    for x, val, lab, col in ((W * 0.25, 8 * k, "% ДНР У ВСУ", BLUE), (W * 0.75, 92 * k, "% ДНР У РФ", RED)):
        d.text((x, H * 0.72), "%d" % round(val), font=font(HEAD, 240), fill=INK, anchor="mm"); d.text((x, H * 0.88), lab, font=font(HEAD, 40), fill=col, anchor="mm")
    title(d, "ЛИЦОМ К ЛИЦУ")
    return im

# 6. три столицы — три решения
def k_tri_stolicy(t, T):
    ok = Okno(-10.0, 42.0, 40.0, 60.0); im = base(ok, countries=("Ukraine", "Russia", "Belarus", "Poland", "Germany", "France", "United Kingdom", "Belgium", "Netherlands", "Italy", "Spain", "Sweden", "Finland", "Norway", "Romania", "Turkey")); d = ImageDraw.Draw(im)
    st = [("БРЮССЕЛЬ", 4.35, 50.85, "ГРАНИЦУ НЕ ДОПУСТИТЬ", BLUE), ("КИЕВ", 30.52, 50.45, "ТРИБУНАЛ В 2027", GOLD), ("МОСКВА", 37.62, 55.75, "«ВЕЧНЫЙ МИР»", RED)]
    for i, (nm, lo, la, say, col) in enumerate(st):
        t0 = 0.5 + i * 1.3; k = ease_out_expo(seg(t, t0, t0 + 0.5))
        if k <= 0: continue
        x, y = ok.xy(lo, la); im = ring(im, x, y, t, t0, col, 2, 60); d = ImageDraw.Draw(im)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=col); d.text((x, y - 60), nm, font=font(HEAD, 40), fill=INK, anchor="mm")
        f = font(HEAD, 36); tw = d.textlength(say, font=f); bx = clamp(x - tw / 2, MX, W - MX - tw - 30); by = y + 30 + (i % 2) * 60
        plate(d, [bx - 14, by - 6, bx + tw + 14, by + 46], (0, 0, 0, 180), 8); d.text((bx, by), say, font=f, fill=col)
    title(d, "ТРИ СТОЛИЦЫ — ТРИ ПОЗИЦИИ")
    if t > 4.6: kicker(d, "ГОВОРЯТ О МИРЕ, ПРЕДМЕТ У КАЖДОЙ СВОЙ", fill=INK)
    return im

# 7. удар и объект
def k_udar_i_obekt(t, T):
    ok = Okno(30.0, 31.1, 50.2, 50.75); im = base(ok, hot="Ukraine"); d = ImageDraw.Draw(im)
    ux, uy = ok.xy(30.55, 50.44); ox, oy = ok.xy(30.49, 50.45)
    im = ring(im, ux, uy, t, 0.4, RED, 3, 120); d = ImageDraw.Draw(im)
    d.ellipse([ux - 12, uy - 12, ux + 12, uy + 12], fill=RED); d.text((ux + 20, uy + 10), "МЕСТО ВЗРЫВА", font=font(HEAD, 34), fill=RED)
    k = ease_io(seg(t, 1.5, 3.0))
    if k > 0:
        l = rgba(); glow_line(l, [(ux, uy), (ux + (ox - ux) * k, uy + (oy - uy) * k)], GOLD, 5); im = over(im, l); d = ImageDraw.Draw(im)
        d.text(((ux + ox) / 2, (uy + oy) / 2 - 60), ("%.1f КМ" % (4.2 * k)).replace(".", ","), font=font(HEAD, 60), fill=INK, anchor="mm")
    if k >= 1:
        d.rectangle([ox - 14, oy - 14, ox + 14, oy + 14], fill=GOLD); d.text((ox - 24, oy - 20), "ЗДАНИЕ ГУР", font=font(HEAD, 34), fill=GOLD, anchor="ra")
    title(d, "УДАР И ОБЪЕКТ")
    if t > 3.6: kicker(d, "ЧЕТЫРЕ КИЛОМЕТРА ДО ОХРАНЯЕМОГО ЗДАНИЯ · КООРДИНАТЫ УСЛОВНЫЕ", fill=INK)
    return im

# 8. спорная граница
def k_spornaya_granica(t, T):
    ok = Okno(35.5, 40.5, 46.3, 49.6); im = base(ok, hot="Ukraine"); d = ImageDraw.Draw(im)
    v1 = [ok.xy(*p) for p in ((36.8, 49.5), (37.2, 48.9), (37.6, 48.4), (38.0, 47.9), (38.3, 47.3), (38.2, 46.6))]
    v2 = [ok.xy(*p) for p in ((36.9, 49.5), (37.5, 48.95), (37.95, 48.5), (38.4, 48.0), (38.7, 47.4), (38.6, 46.6))]
    k1 = ease_io(seg(t, 0.4, 1.8)); k2 = ease_io(seg(t, 2.0, 3.4))
    l = rgba(); glow_line(l, v1, BLUE, 6, k1); im = over(im, l); d = ImageDraw.Draw(im)
    if k2 > 0:
        n = max(2, int(len(v2) * k2)); pts = v2[:n]
        for i in range(0, len(pts) - 1): 
            if i % 2 == 0: d.line([pts[i], pts[i + 1]], fill=RED, width=7)
    if k1 > 0.9: d.text((v1[2][0] - 30, v1[2][1]), "ВЕРСИЯ КИЕВА", font=font(HEAD, 36), fill=BLUE, anchor="rm")
    if k2 > 0.9: d.text((v2[2][0] + 30, v2[2][1]), "ВЕРСИЯ МОСКВЫ", font=font(HEAD, 36), fill=RED, anchor="lm")
    title(d, "ДВЕ ЛИНИИ ОДНОЙ ГРАНИЦЫ")
    if t > 4.0: kicker(d, "СТОРОНЫ ПО-РАЗНОМУ ПРОВОДЯТ ДАЖЕ НАЧАЛЬНУЮ ЛИНИЮ", fill=INK)
    return im

# 9. флаги на столицах (плашки-флаги кодом)
FLAGS = {"UA": [(0, 87, 183), (255, 215, 0)], "RU": [(255, 255, 255), (0, 57, 166), (213, 43, 30)], "US": [(178, 34, 52), (255, 255, 255), (60, 59, 110)], "EU": [(0, 51, 153), (255, 204, 0)], "DE": [(0, 0, 0), (221, 0, 0), (255, 206, 0)]}
def flag(code, w=120, h=76):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cols = FLAGS.get(code, [GREY])
    if code == "EU":
        d.rectangle([0, 0, w, h], fill=cols[0] + (255,))
        for i in range(12):
            a = i / 12 * 2 * math.pi; x = w / 2 + 24 * math.cos(a); y = h / 2 + 24 * math.sin(a); d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=cols[1] + (255,))
    elif code == "US":
        for i in range(7): d.rectangle([0, i * h / 7, w, (i + 1) * h / 7], fill=(cols[0] if i % 2 == 0 else cols[1]) + (255,))
        d.rectangle([0, 0, w * 0.4, h * 0.54], fill=cols[2] + (255,))
    else:
        n = len(cols)
        for i, c in enumerate(cols): d.rectangle([0, i * h / n, w, (i + 1) * h / n], fill=c + (255,))
    return im
def k_flagi_na_stolicah(t, T):
    ok = Okno(-90.0, 45.0, 30.0, 62.0); im = base(ok, countries=("United States of America", "Canada", "United Kingdom", "France", "Germany", "Poland", "Ukraine", "Russia", "Belgium", "Spain", "Italy", "Sweden", "Norway", "Finland", "Belarus", "Turkey", "Mexico")); d = ImageDraw.Draw(im)
    caps = [("ВАШИНГТОН", -77.04, 38.9, "US"), ("БРЮССЕЛЬ", 4.35, 50.85, "EU"), ("БЕРЛИН", 13.4, 52.52, "DE"), ("КИЕВ", 30.52, 50.45, "UA"), ("МОСКВА", 37.62, 55.75, "RU")]
    for i, (nm, lo, la, code) in enumerate(caps):
        t0 = 0.4 + i * 0.7; k = ease_out_expo(seg(t, t0, t0 + 0.5))
        if k <= 0: continue
        x, y = ok.xy(lo, la); x = clamp(x, MX + 20, W - MX - 150); fl = flag(code); fl = fl.resize((int(fl.width * (0.6 + 0.4 * k)), int(fl.height * (0.6 + 0.4 * k))))
        d.line([(x, y), (x, y - 110)], fill=INK, width=4); im.alpha_composite(fl, (int(x), int(y - 110 - fl.height + 2))); d = ImageDraw.Draw(im)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=INK); d.text((x + 10, y + 8), nm, font=font(HEAD, 30), fill=INK)
    title(d, "КТО ЗА СТОЛОМ")
    if t > 4.4: kicker(d, "ПЯТЬ СТОЛИЦ — ПЯТЬ ПРОЧТЕНИЙ ОДНОГО ТЕКСТА", fill=INK)
    return im

# 10. стрелка наступления
def k_strelka_nastupleniya(t, T):
    ok = Okno(36.2, 39.2, 47.6, 49.4); im = base(ok, hot="Ukraine"); d = ImageDraw.Draw(im)
    a = ok.xy(38.3, 48.3); b = ok.xy(37.5, 48.68); k = ease_io(seg(t, 0.5, 3.2))
    ex, ey = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; ang = math.atan2(b[1] - a[1], b[0] - a[0])
    L = math.hypot(ex - a[0], ey - a[1]); wdt = 70
    if L > 10:
        px, py = -math.sin(ang) * wdt, math.cos(ang) * wdt; hx, hy = math.cos(ang) * 90, math.sin(ang) * 90
        body = [(a[0] + px / 2, a[1] + py / 2), (ex - hx + px / 2, ey - hy + py / 2), (ex - hx + px, ey - hy + py), (ex, ey), (ex - hx - px, ey - hy - py), (ex - hx - px / 2, ey - hy - py / 2), (a[0] - px / 2, a[1] - py / 2)]
        l = rgba(); ImageDraw.Draw(l).polygon(body, fill=RED + (170,), outline=RED + (255,)); im = over(im, l.filter(ImageFilter.GaussianBlur(0.8))); d = ImageDraw.Draw(im)
    for nm, lo, la in (("КРАМАТОРСК", 37.58, 48.72), ("ДРУЖКОВКА", 37.53, 48.62), ("КОНСТАНТИНОВКА", 37.71, 48.53)):
        x, y = ok.xy(lo, la); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=INK); d.text((x - 16, y - 18), nm, font=font(HEAD, 30), fill=INK, anchor="ra")
    if k > 0.3: d.text((a[0] + 30, a[1] + 40), "ДЕКАБРЬ 2026", font=font(HEAD, 44), fill=RED)
    title(d, "НАПРАВЛЕНИЕ УДАРА")
    if t > 3.8: kicker(d, "ОТ КОНСТАНТИНОВКИ К КРАМАТОРСКУ · СХЕМА", fill=INK)
    return im

KINDS = {"front_sdvig": (k_front_sdvig, 6.0), "radius_ohvata": (k_radius_ohvata, 5.5), "marshrut_evakuacii": (k_marshrut_evakuacii, 6.5), "dolya_strany": (k_dolya_strany, 5.5),
         "dve_strany_cifry": (k_dve_strany_cifry, 5.0), "tri_stolicy": (k_tri_stolicy, 6.5), "udar_i_obekt": (k_udar_i_obekt, 5.5), "spornaya_granica": (k_spornaya_granica, 6.0),
         "flagi_na_stolicah": (k_flagi_na_stolicah, 6.0), "strelka_nastupleniya": (k_strelka_nastupleniya, 5.5)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
