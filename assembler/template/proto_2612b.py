#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ВТОРАЯ ПАРТИЯ ПРОТОТИПОВ 26.12.2026 («раскатаешь — ещё 10 сделай новых»). Чистый PIL, интерфейс fx-proba.
Виды: perevod_termina · hronika_lenta · schetchik_dney · karta_udar · tsitata_slova · vesy · dva_chisla · marshrut_stolic · dosye_shtamp · tablo_golosov"""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, BODY, BODYB, clamp, seg, ease_out, ease_out_expo, ease_io,
                        text_fit, plate, rgba, over, Okno, draw_country, glow_line, title, kicker)

# 1. ПЕРЕВОД ТЕРМИНА — фирменный приём канала: фраза политика → что это значит на человеческом
def k_perevod_termina(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ПЕРЕВОД С ДИПЛОМАТИЧЕСКОГО")
    k1 = ease_out(seg(t, 0.2, 0.8)); f = font(HEAD, 110)
    d.text((W / 2, H * 0.40 - (1 - k1) * 40), "«ВЕЧНЫЙ МИР»", font=f, fill=(INK[0], INK[1], INK[2], int(255 * k1)) if False else INK, anchor="mm")
    d.text((W / 2, H * 0.40 + 90), "ВЛАДИМИР ПУТИН · 25 ДЕКАБРЯ", font=font(HEAD, 34), fill=GREY, anchor="mm")
    k2 = ease_io(seg(t, 1.6, 2.2)); yl = H * 0.54
    if k2 > 0: d.line([(W / 2 - 300 * k2, yl), (W / 2 + 300 * k2, yl)], fill=TEAL, width=6)
    k3 = ease_out_expo(seg(t, 2.3, 2.9))
    if k3 > 0:
        txt = "ТОТ, КОТОРЫЙ СЛЕДУЮЩАЯ ВЛАСТЬ В КИЕВЕ НЕ СМОЖЕТ ОТМЕНИТЬ"
        text_fit(d, (W / 2, H * 0.68 + (1 - k3) * 40), txt, HEAD, 64, W - 2 * MX, TEAL, anchor="mm")
    if t > 4.2: kicker(d, "ПЕРЕВОД: УСЛОВИЯ ЗАВИСЯТ ОТ ТОГО, КТО ПОДПИШЕТ, А НЕ ОТ СЛОВА «НАВСЕГДА»", fill=INK)
    return im

# 2. ЛЕНТА ХРОНИКИ — даты едут лентой, события встают булавками
def k_hronika_lenta(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ОПЕРАЦИЯ «ВИВАЛЬДИ» ПО ДАТАМ")
    ev = [(0.0, "АВГУСТ", "начало операции"), (0.3, "ОКТЯБРЬ", "Билецкий: «завершена»"), (0.62, "НОЯБРЬ", "тишина"), (1.0, "ДЕКАБРЬ", "«возобновлена», +100 км²")]
    y = H * 0.56; shift = -ease_io(seg(t, 0.0, T)) * 220
    x0, x1 = MX + 120, W - MX - 120
    d.line([(MX, y), (W - MX, y)], fill=(60, 62, 70), width=6)
    for i in range(0, 13):
        x = x0 + (x1 - x0) * i / 12 + shift * 0.2; d.line([(x, y - 14), (x, y + 14)], fill=(90, 92, 100), width=3)
    for i, (p, mes, lab) in enumerate(ev):
        t0 = 0.6 + i * 0.9; kk = ease_out_expo(seg(t, t0, t0 + 0.4))
        if kk <= 0: continue
        x = x0 + (x1 - x0) * p + shift * 0.2; col = RED if i in (1, 3) else INK
        d.line([(x, y), (x, y - 120 * kk)], fill=col, width=5); d.ellipse([x - 14 * kk, y - 14 * kk, x + 14 * kk, y + 14 * kk], fill=col)
        d.text((x, y - 150), mes, font=font(HEAD, 40), fill=col, anchor="mm")
        tf = font(HEAD, 30); tw = d.textlength(lab, font=tf); tx = clamp(x - tw / 2, MX, W - MX - tw)
        d.text((tx, y + 40 + (i % 2) * 44), lab, font=tf, fill=GREY)
    if t > 4.6: kicker(d, "ЗАВЕРШЕНА В ОКТЯБРЕ — ВОЗОБНОВЛЕНА В ДЕКАБРЕ. ЧТО МЕЖДУ НИМИ?", fill=INK)
    return im

# 3. СЧЁТЧИК ДНЕЙ — крупное число дней щёлкает, календарные листы слетают
def k_schetchik_dney(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "СКОЛЬКО ДНЕЙ БЕЗ ОТВЕТА")
    n = int(12 * ease_out(seg(t, 0.3, 3.0)))
    d.text((W * 0.30, H * 0.52), "%d" % n, font=font(HEAD, 420), fill=INK, anchor="mm")
    d.text((W * 0.30, H * 0.82), "ДНЕЙ", font=font(HEAD, 70), fill=RED, anchor="mm")
    px, py, pw, ph = W * 0.60, H * 0.22, 520, 600
    for i in range(3, -1, -1):
        off = i * 10; d.rounded_rectangle([px + off, py + off, px + pw + off, py + ph + off], radius=18, fill=(40 + i * 6, 42 + i * 6, 48 + i * 6))
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=18, fill=(230, 226, 214)); d.rectangle([px, py, px + pw, py + 110], fill=RED)
    d.text((px + pw / 2, py + 55), "ДЕКАБРЬ", font=font(HEAD, 54), fill=INK, anchor="mm")
    day = 14 + n; d.text((px + pw / 2, py + 360), "%d" % day, font=font(HEAD, 300), fill=(40, 38, 36), anchor="mm")
    k = (t * 3.5) % 1.0
    if n > 0 and k < 0.3:
        lay = rgba(); dl = ImageDraw.Draw(lay); yy = py + ph * (k / 0.3) * 0.5
        dl.polygon([(px, py + 110), (px + pw, py + 110), (px + pw, py + 110 + yy), (px, py + 110 + yy)], fill=(230, 226, 214, int(255 * (1 - k / 0.3)))); im = over(im, lay); d = ImageDraw.Draw(im)
    if t > 3.4: kicker(d, "ДВЕНАДЦАТЬ ДНЕЙ МЕЖДУ ДВУМЯ ВЗРЫВАМИ В КИЕВЕ", fill=INK)
    return im

# 4. КАРТА УДАРА — кольца ударной волны на точке, подпись места и времени
def k_karta_udar(t, T):
    ok = Okno(29.0, 32.5, 49.6, 51.3); im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    draw_country(lay, ok, "Ukraine", (30, 32, 38, 255)); draw_country(lay, ok, "Belarus", (24, 26, 31, 255)); im = over(im, lay); d = ImageDraw.Draw(im)
    x, y = ok.xy(30.52, 50.45)
    for i in range(4):
        ph = ((t - 0.6) / 1.6 + i / 4) % 1.0
        if t > 0.6:
            r = 20 + 260 * ph; a = int(220 * (1 - ph) ** 1.5); ring = rgba(); ImageDraw.Draw(ring).ellipse([x - r, y - r, x + r, y + r], outline=RED + (a,), width=6); im = over(im, ring)
    d = ImageDraw.Draw(im); k = ease_out_expo(seg(t, 0.5, 0.8))
    if k > 0:
        fl = rgba(); ImageDraw.Draw(fl).ellipse([x - 60 * k, y - 60 * k, x + 60 * k, y + 60 * k], fill=(255, 240, 200, int(255 * (1 - seg(t, 0.8, 1.6))))); im = over(im, fl.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=RED); d.text((x + 26, y - 24), "КИЕВ", font=font(HEAD, 44), fill=INK)
    k2 = ease_out(seg(t, 1.4, 1.9))
    if k2 > 0:
        plate(d, [x + 26, y + 30, x + 26 + 520 * k2, y + 120]); 
        if k2 > 0.8: d.text((x + 44, y + 42), "ВЗРЫВ АВТОМОБИЛЯ · 06:40", font=font(HEAD, 38), fill=INK)
    title(d, "ГДЕ И КОГДА")
    if t > 3.6: kicker(d, "ВТОРОЙ СЛУЧАЙ ЗА ДВЕНАДЦАТЬ ДНЕЙ В СТОЛИЦЕ", fill=INK)
    return im

# 5. ЦИТАТА СЛОВАМИ — реплика появляется по словам, подпись говорящего, без фото
def k_tsitata_slova(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    words = "УСТУПАТЬ НЕ ХОЧЕТ НИ ОДНА СТОРОНА — ОСОБЕННО РОССИЯ".split()
    n = int(len(words) * ease_io(seg(t, 0.3, 3.0))); f = font(HEAD, 84)
    lines, cur = [], []
    for w in words[:n]:
        trial = " ".join(cur + [w])
        if d.textlength(trial, font=f) > W - 2 * MX - 200: lines.append(" ".join(cur)); cur = [w]
        else: cur.append(w)
    if cur: lines.append(" ".join(cur))
    d.rectangle([MX, H * 0.28, MX + 14, H * 0.28 + 100 * max(1, len(lines))], fill=RED)
    for i, l in enumerate(lines):
        col = RED if "РОССИЯ" in l and n == len(words) else INK
        d.text((MX + 60, H * 0.28 + i * 100), l, font=f, fill=INK)
    if n == len(words):
        k = ease_out(seg(t, 3.0, 3.5)); d.text((MX + 60, H * 0.28 + len(lines) * 100 + 30), "МАРКО РУБИО · ГОССЕКРЕТАРЬ США", font=font(HEAD, int(40 * k) + 1), fill=GREY)
    title(d, "СКАЗАНО ВСЛУХ")
    if t > 4.4: kicker(d, "А ЧТО ИМЕННО ПРЕДЛОЖЕНО КАЖДОЙ СТОРОНЕ — НЕ СКАЗАНО", fill=INK)
    return im

# 6. ВЕСЫ — две чаши, требования падают гирями, перекос
def k_vesy(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ЧТО КЛАДУТ НА СТОЛ")
    L = ["ТРИБУНАЛ", "КОМПЕНСАЦИИ", "ГРАНИЦЫ 1991"]; R = ["ПРИЗНАНИЕ ДНР/ЛНР", "ЗОНА БЕЗОПАСНОСТИ"]
    nl = min(len(L), int(ease_io(seg(t, 0.6, 3.0)) * len(L) + 0.999)); nr = min(len(R), int(ease_io(seg(t, 1.0, 3.4)) * len(R) + 0.999))
    tilt = (nl * 1.0 - nr * 1.2) * 0.05; cx, cy = W / 2, H * 0.50; arm = 560
    d.rectangle([cx - 14, cy, cx + 14, H * 0.86], fill=(70, 72, 80)); d.polygon([(cx - 120, H * 0.86), (cx + 120, H * 0.86), (cx, H * 0.80)], fill=(70, 72, 80))
    ax, ay = cx - arm * math.cos(tilt), cy + arm * math.sin(tilt); bx, by = cx + arm * math.cos(tilt), cy - arm * math.sin(tilt)
    d.line([(ax, ay), (bx, by)], fill=INK, width=12)
    for (px, py, items, nn, col) in ((ax, ay, L, nl, BLUE), (bx, by, R, nr, RED)):
        d.line([(px, py), (px, py + 160)], fill=GREY, width=4); d.rounded_rectangle([px - 230, py + 160, px + 230, py + 200], radius=10, fill=(60, 62, 70))
        for i in range(nn):
            d.rounded_rectangle([px - 200, py + 150 - (i + 1) * 54, px + 200, py + 150 - i * 54 - 6], radius=8, fill=col)
            text_fit(d, (px, py + 150 - i * 54 - 30), items[i], HEAD, 32, 380, INK, anchor="mm")
    d.text((ax, H * 0.90), "КИЕВ", font=font(HEAD, 40), fill=BLUE, anchor="mm"); d.text((bx, H * 0.90), "МОСКВА", font=font(HEAD, 40), fill=RED, anchor="mm")
    if t > 4.2: kicker(d, "ПОСРЕДНИК ЕЩЁ НЕ НАЗВАЛ, ЧТО ВЕСИТ БОЛЬШЕ", fill=INK)
    return im

# 7. ДВА ЧИСЛА — цифры растут навстречу, столбики
def k_dva_chisla(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ЗАЯВЛЕНО И ПОКАЗАНО")
    k = ease_out(seg(t, 0.4, 2.8)); a = 100 * k; b = 0 * k
    for i, (val, lab, col, x) in enumerate(((a, "КМ² ВЕРНУЛИ — БИЛЕЦКИЙ", RED, W * 0.28), (b, "КМ² НА КАРТЕ DEEPSTATE", GREY, W * 0.72))):
        d.text((x, H * 0.40), "%d" % round(val), font=font(HEAD, 300), fill=col, anchor="mm")
        hh = 220 * (val / 100.0); d.rectangle([x - 180, H * 0.78 - hh, x + 180, H * 0.78], fill=col)
        text_fit(d, (x, H * 0.835), lab, HEAD, 32, 600, INK, anchor="mm")
    d.line([(W / 2, H * 0.22), (W / 2, H * 0.80)], fill=(60, 62, 70), width=4)
    if t > 3.4: kicker(d, "СТО ПРОТИВ НУЛЯ: ГДЕ ПРОХОДИТ ЛИНИЯ?", fill=INK)
    return im

# 8. МАРШРУТ СТОЛИЦ — дуги между столицами, прыгающая точка
def k_marshrut_stolic(t, T):
    ok = Okno(-80.0, 40.0, 30.0, 62.0); im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    for a in ("United States of America", "Canada", "United Kingdom", "France", "Germany", "Poland", "Ukraine", "Russia", "Belgium", "Spain", "Italy", "Sweden", "Norway", "Finland", "Belarus", "Turkey"): draw_country(lay, ok, a, (30, 32, 38, 255), (46, 48, 56, 255), 1)
    im = over(im, lay); d = ImageDraw.Draw(im)
    pts = [("ВАШИНГТОН", -77.04, 38.9), ("БРЮССЕЛЬ", 4.35, 50.85), ("КИЕВ", 30.52, 50.45), ("МОСКВА", 37.62, 55.75)]
    xy = [ok.xy(lo, la) for _, lo, la in pts]
    for i in range(len(xy) - 1):
        t0 = 0.6 + i * 1.2; k = ease_io(seg(t, t0, t0 + 1.0))
        if k <= 0: continue
        (x0, y0), (x1, y1) = xy[i], xy[i + 1]; arc = []
        for j in range(0, int(60 * k) + 1):
            u = j / 60; arc.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - math.sin(u * math.pi) * 160))
        lay = rgba(); glow_line(lay, arc, GOLD if i < 2 else RED, 6); im = over(im, lay); d = ImageDraw.Draw(im)
        if arc: d.ellipse([arc[-1][0] - 12, arc[-1][1] - 12, arc[-1][0] + 12, arc[-1][1] + 12], fill=INK)
    for (nm, _, _), (x, y) in zip(pts, xy):
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=INK); d.text((x, y - 44), nm, font=font(HEAD, 34), fill=INK, anchor="mm")
    title(d, "КУДА ЕЗДЯТ УСЛОВИЯ")
    if t > 4.4: kicker(d, "ВАШИНГТОН — БРЮССЕЛЬ — КИЕВ — МОСКВА: ОДИН СПИСОК, ЧЕТЫРЕ ПРОЧТЕНИЯ", fill=INK)
    return im

# 9. ДОСЬЕ СО ШТАМПОМ — папка выезжает, строки печатаются, штамп бьёт
def k_dosye_shtamp(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ПРОВЕРКА ЗАЯВЛЕНИЯ")
    k = ease_out(seg(t, 0.1, 0.7)); px, py, pw, ph = W * 0.18, H * 0.20 + (1 - k) * 300, W * 0.64, H * 0.66
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=14, fill=(226, 220, 200)); d.rectangle([px, py, px + pw, py + 70], fill=(180, 170, 140))
    d.text((px + 30, py + 18), "ДЕЛО № 2026-12 · «ВИВАЛЬДИ»", font=font(HEAD, 36), fill=(40, 38, 36))
    rows = [("ЗАЯВИЛ", "Билецкий, командующий «Центр»"), ("ЧТО", "вернули 100 км² у Жеребца"), ("ИСТОЧНИК", "собственное сообщение"), ("КАРТА DEEPSTATE", "участки за РФ"), ("ПРЕЖНИЙ ОТЧЁТ", "октябрь: «операция завершена»")]
    for i, (kk_, v) in enumerate(rows):
        vis = seg(t, 0.9 + i * 0.5, 1.3 + i * 0.5)
        if vis <= 0: continue
        y = py + 110 + i * 86; d.text((px + 40, y), kk_, font=font(HEAD, 30), fill=(120, 110, 90)); d.text((px + 40, y + 34), v[:int(len(v) * vis)], font=font(BODYB, 34), fill=(40, 38, 36))
    ks = ease_out_expo(seg(t, 4.0, 4.3))
    if ks > 0:
        sc = 1.8 - 0.8 * ks; st = Image.new("RGBA", (900, 260), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([10, 10, 890, 250], radius=20, outline=RED + (255,), width=14); sd.text((450, 130), "НЕ ПОДТВЕРЖДЕНО", font=font(HEAD, 110), fill=RED + (255,), anchor="mm")
        st = st.rotate(-12, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * sc), int(st.height * sc)))
        lay = rgba(); lay.alpha_composite(st, (int(px + pw * 0.45 - st.width / 2), int(py + ph * 0.60 - st.height / 2))); im = over(im, lay); d = ImageDraw.Draw(im)
    if t > 4.8: kicker(d, "ПОКА КАРТА НЕ ИЗМЕНИЛАСЬ — ЭТО ЗАГОЛОВОК, А НЕ РЕЗУЛЬТАТ", fill=INK)
    return im

# 10. ТАБЛО ГОЛОСОВ — перекидные цифры, «за / против», порог
def k_tablo_golosov(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "СЕНАТ США · ГОЛОСОВАНИЕ")
    k = ease_out(seg(t, 0.4, 3.2)); za, pr = int(52 * k), int(47 * k)
    for i, (val, lab, col, x) in enumerate(((za, "ЗА", TEAL, W * 0.30), (pr, "ПРОТИВ", RED, W * 0.70))):
        s = "%02d" % val
        for j, ch in enumerate(s):
            bx = x - 150 + j * 160; d.rounded_rectangle([bx, H * 0.30, bx + 140, H * 0.62], radius=16, fill=(30, 32, 38)); d.line([(bx, H * 0.46), (bx + 140, H * 0.46)], fill=BG, width=6)
            d.text((bx + 70, H * 0.46), ch, font=font(HEAD, 220), fill=col, anchor="mm")
        d.text((x, H * 0.72), lab, font=font(HEAD, 60), fill=col, anchor="mm")
    d.line([(W / 2, H * 0.26), (W / 2, H * 0.80)], fill=(60, 62, 70), width=4)
    d.text((W / 2, H * 0.86), "ПОРОГ — 51", font=font(HEAD, 40), fill=GREY, anchor="mm")
    if za >= 51 and t > 3.4:
        kk = ease_out_expo(seg(t, 3.4, 3.8)); d.text((W / 2, H * 0.16), "ПРИНЯТО", font=font(HEAD, int(80 * kk) + 1), fill=TEAL, anchor="mm")
    if t > 4.4: kicker(d, "ЦИФРЫ УСЛОВНЫЕ — ПРОТОТИП ТАБЛО", fill=GREY)
    return im

KINDS = {"perevod_termina": (k_perevod_termina, 6.0), "hronika_lenta": (k_hronika_lenta, 6.5), "schetchik_dney": (k_schetchik_dney, 5.5), "karta_udar": (k_karta_udar, 5.5),
         "tsitata_slova": (k_tsitata_slova, 6.0), "vesy": (k_vesy, 6.0), "dva_chisla": (k_dva_chisla, 5.5), "marshrut_stolic": (k_marshrut_stolic, 6.5),
         "dosye_shtamp": (k_dosye_shtamp, 6.5), "tablo_golosov": (k_tablo_golosov, 6.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else "vesy"; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
