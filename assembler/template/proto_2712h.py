#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья З — ЭКОНОМИКА И САНКЦИИ (10)."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, title, kicker)
def canvas(ttl): im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, ttl); return im, d

def k_kurs_valyut(t, T):
    im, d = canvas("КУРС ГРИВНЫ К ДОЛЛАРУ"); rnd = random.Random(11); vals = [41.0]; 
    for i in range(40): vals.append(vals[-1] + rnd.uniform(-0.25, 0.4))
    k = ease_io(seg(t, 0.4, 4.0)); n = max(2, int(len(vals) * k)); x0, x1, y0, y1 = MX, W - MX, H * 0.25, H * 0.80; lo, hi = min(vals) - 0.5, max(vals) + 0.5
    pts = [(x0 + (x1 - x0) * i / (len(vals) - 1), y1 - (y1 - y0) * (v - lo) / (hi - lo)) for i, v in enumerate(vals[:n])]
    for j in range(5): y = y0 + (y1 - y0) * j / 4; d.line([(x0, y), (x1, y)], fill=(36, 38, 44), width=2); d.text((x0 - 10, y), "%.0f" % (hi - (hi - lo) * j / 4), font=font(HEAD, 24), fill=GREY, anchor="rm")
    d.line(pts, fill=RED, width=6, joint="curve"); px, py = pts[-1]; p = (t * 1.5) % 1.0; r = 10 + 30 * p; l = rgba(); ImageDraw.Draw(l).ellipse([px - r, py - r, px + r, py + r], outline=RED + (int(220 * (1 - p)),), width=4); im = over(im, l); d = ImageDraw.Draw(im)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=INK); d.text((min(px + 20, W - MX - 260), py - 70), ("%.2f ₴" % vals[n - 1]).replace(".", ","), font=font(HEAD, 60), fill=INK)
    if t > 4.2: kicker(d, "ЦИФРЫ УСЛОВНЫЕ — ПРОТОТИП ГРАФИКА", fill=GREY)
    return im

def k_barrel_cena(t, T):
    im, d = canvas("ЦЕНА БАРРЕЛЯ"); cx, y0, y1 = W * 0.28, H * 0.22, H * 0.84; k = ease_out(seg(t, 0.4, 3.0)); price = 58 * k
    d.rounded_rectangle([cx - 160, y0, cx + 160, y1], radius=40, fill=(40, 42, 48)); 
    for yy in (y0 + 40, (y0 + y1) / 2, y1 - 40): d.line([(cx - 160, yy), (cx + 160, yy)], fill=(60, 62, 70), width=6)
    lvl = min(y1 - (y1 - y0) * clamp(price / 100), y1 - 40); d.rounded_rectangle([cx - 150, lvl, cx + 150, y1 - 10], radius=20, fill=(40, 40, 30)); d.rectangle([cx - 150, lvl, cx + 150, lvl + 10], fill=GOLD)
    por = y1 - (y1 - y0) * 0.7; d.line([(cx - 200, por), (cx + 200, por)], fill=RED, width=5); d.text((cx + 220, por), "ПОРОГ БЮДЖЕТА · 70 $", font=font(HEAD, 32), fill=RED, anchor="lm")
    d.text((W * 0.62, H * 0.42), "%d $" % int(price), font=font(HEAD, 220), fill=INK); d.text((W * 0.62, H * 0.66), "ЗА БАРРЕЛЬ URALS · УСЛОВНО", font=font(HEAD, 36), fill=GREY)
    return im

def k_truba_gaz(t, T):
    im, d = canvas("ВЕНТИЛЬ"); y = H * 0.52; d.rectangle([MX, y - 70, W - MX, y + 70], fill=(60, 62, 70)); d.rectangle([MX, y - 70, W - MX, y - 56], fill=(90, 92, 102))
    k = seg(t, 2.6, 3.4); flow = 1 - k
    for i in range(40):
        ph = ((t * 0.9) + i / 40) % 1.0; x = MX + (W - 2 * MX) * ph
        if x < W * 0.5 or flow > 0.5: d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=BLUE if (x < W * 0.5 or flow > 0.5) else (60, 62, 70))
    vx = W * 0.5; d.rectangle([vx - 30, y - 150, vx + 30, y - 70], fill=(90, 92, 102)); ang = -k * math.pi / 2
    d.line([(vx - 90 * math.cos(ang), y - 150 - 90 * math.sin(ang)), (vx + 90 * math.cos(ang), y - 150 + 90 * math.sin(ang))], fill=RED if k > 0.5 else GOLD, width=18)
    d.text((W * 0.5, H * 0.80), "ПОСТАВКИ ОСТАНОВЛЕНЫ" if k >= 1 else "%d МЛН М³ В СУТКИ" % int(40 * flow), font=font(HEAD, 70), fill=RED if k >= 1 else INK, anchor="mm")
    return im

def k_zamok_sankcii(t, T):
    im, d = canvas("ПАКЕТЫ САНКЦИЙ"); x0, y0 = W * 0.22, H * 0.78
    for i in range(19):
        kk = ease_out_expo(seg(t, 0.3 + i * 0.16, 0.6 + i * 0.16))
        if kk <= 0: continue
        r, c = divmod(i, 7); x = x0 + c * 150 + (r % 2) * 75; y = y0 - r * 70 - (1 - kk) * 300; d.rounded_rectangle([x, y, x + 140, y + 60], radius=6, fill=(110, 60, 50)); d.text((x + 70, y + 30), "%d" % (i + 1), font=font(HEAD, 30), fill=INK, anchor="mm")
    k = ease_out_expo(seg(t, 3.5, 3.9))
    if k > 0:
        lx, ly = W * 0.80, H * 0.50; d.rounded_rectangle([lx - 90 * k, ly - 40, lx + 90 * k, ly + 120], radius=16, fill=GOLD); d.arc([lx - 60, ly - 140, lx + 60, ly - 20], start=180, end=360, fill=GOLD, width=22); d.line([(lx - 60, ly - 80), (lx - 60, ly - 40)], fill=GOLD, width=22); d.line([(lx + 60, ly - 80), (lx + 60, ly - 40)], fill=GOLD, width=22)
        d.text((lx, ly + 170), "19-Й ПАКЕТ", font=font(HEAD, 44), fill=GOLD, anchor="mm")
    return im

def k_torty_byudzhet(t, T):
    im, d = canvas("ИЗ ЧЕГО СЛОЖЕН СЧЁТ"); cx, cy, R = W * 0.35, H * 0.55, 300; parts = [("ОРУЖИЕ", 45, RED), ("БЮДЖЕТ КИЕВА", 30, BLUE), ("ВОССТАНОВЛЕНИЕ", 15, TEAL), ("ПРОЧЕЕ", 10, GREY)]
    k = ease_io(seg(t, 0.4, 3.0)); a0 = -90; shown = 360 * k
    for i, (nm, pct, col) in enumerate(parts):
        sw = 360 * pct / 100; e = min(sw, max(0, shown - (a0 + 90))); 
        if e <= 0: a0 += sw; continue
        off = 24 if (i == 0 and t > 3.2) else 0; ang = math.radians(a0 + sw / 2); ox, oy = off * math.cos(ang), off * math.sin(ang)
        d.pieslice([cx - R + ox, cy - R + oy, cx + R + ox, cy + R + oy], start=a0, end=a0 + e, fill=col); a0 += sw
    for i, (nm, pct, col) in enumerate(parts):
        y = H * 0.32 + i * 90; d.rectangle([W * 0.62, y, W * 0.62 + 40, y + 40], fill=col); d.text((W * 0.62 + 60, y + 20), "%s · %d %%" % (nm, pct), font=font(HEAD, 40), fill=INK, anchor="lm")
    if t > 3.6: kicker(d, "ДОЛИ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

def k_vesy_import_eksport(t, T):
    im, d = canvas("ИМПОРТ — ЭКСПОРТ"); k = ease_io(seg(t, 0.4, 3.0)); y1, y2 = H * 0.40, H * 0.64
    for y, col, lab, w, dirr in ((y1, RED, "ИМПОРТ · 60 МЛРД", 120 * k, 1), (y2, TEAL, "ЭКСПОРТ · 36 МЛРД", 72 * k, -1)):
        x0, x1 = (MX + 100, W - MX - 200) if dirr > 0 else (W - MX - 100, MX + 200); ex = x0 + (x1 - x0) * k
        d.line([(x0, y), (ex, y)], fill=col, width=int(w) + 2); d.polygon([(ex, y - w - 30), (ex + dirr * (w + 40), y), (ex, y + w + 30)], fill=col)
        d.text((W / 2, y - w / 2 - 60 if dirr > 0 else y + w / 2 + 60), lab, font=font(HEAD, 44), fill=col, anchor="mm")
    if t > 3.4: kicker(d, "ШИРИНА СТРЕЛКИ — ОБЪЁМ. ЦИФРЫ УСЛОВНЫЕ", fill=GREY)
    return im

def k_monety_padayut(t, T):
    im, d = canvas("ВЗНОС СТРАНЫ"); x = W * 0.30; base = H * 0.84; k = ease_io(seg(t, 0.3, 4.0)); n = int(22 * k)
    d.rounded_rectangle([x - 240, base - 40, x + 240, base + 60], radius=20, fill=(50, 52, 60))
    for i in range(n):
        p = clamp((k * 22 - i)); y = base - 40 - i * 18 - (1 - p) * 500 if p < 1 else base - 40 - i * 18; d.ellipse([x - 150, y - 16, x + 150, y + 16], fill=GOLD, outline=(160, 120, 20), width=3)
    d.text((W * 0.60, H * 0.45), "%d МЛРД €" % int(22 * k), font=font(HEAD, 160), fill=INK); d.text((W * 0.60, H * 0.64), "ГЕРМАНИЯ · ВЗНОС 2026 · УСЛОВНО", font=font(HEAD, 36), fill=GREY)
    return im

def k_birzha_svechi(t, T):
    im, d = canvas("ДЕСЯТЬ ТОРГОВЫХ ДНЕЙ"); rnd = random.Random(5); o = 100.0; cw = (W - 2 * MX) / 24; y0, y1 = H * 0.22, H * 0.80
    for i in range(20):
        k = ease_out_expo(seg(t, 0.3 + i * 0.18, 0.6 + i * 0.18))
        if k <= 0: break
        c = o + rnd.uniform(-4, 3); hi, lo = max(o, c) + rnd.uniform(0, 2), min(o, c) - rnd.uniform(0, 2); col = TEAL if c >= o else RED
        x = MX + 40 + i * cw * 1.15; sy = lambda v: y1 - (y1 - y0) * (v - 70) / 45
        d.line([(x, sy(hi)), (x, sy(lo))], fill=col, width=3); d.rectangle([x - 14, sy(max(o, c)), x + 14, sy(min(o, c)) + 1], fill=col); o = c
    if t > 4.0: text_fit(d, (W - MX, H * 0.86), "СЕРИЯ ИЗ КРАСНЫХ — ПОСЛЕ ЗАЯВЛЕНИЯ · УСЛОВНО", HEAD, 36, W * 0.6, GREY, anchor="rm")
    return im

def k_schet_na_oplatu(t, T):
    im, d = canvas("СЧЁТ"); x0, y0 = W * 0.22, H * 0.16; d.rectangle([x0, y0, x0 + 1080, y0 + 760], fill=(232, 228, 216)); d.text((x0 + 40, y0 + 30), "СЧЁТ № 2027/01 · ПЛАТЕЛЬЩИК: НАЛОГОПЛАТЕЛЬЩИКИ ЕС", font=font(HEAD, 32), fill=(40, 38, 36))
    rows = [("ВООРУЖЕНИЕ", "40,0"), ("БЮДЖЕТНАЯ ПОДДЕРЖКА", "27,0"), ("ВОССТАНОВЛЕНИЕ", "13,5"), ("ПРОЦЕНТЫ ПО ЗАЙМАМ", "9,5")]
    for i, (nm, v) in enumerate(rows):
        kk = seg(t, 0.6 + i * 0.6, 1.0 + i * 0.6)
        if kk <= 0: continue
        y = y0 + 120 + i * 90; d.text((x0 + 40, y), nm[:int(len(nm) * kk)], font=font(HEAD, 40), fill=(40, 38, 36)); 
        if kk >= 1: d.text((x0 + 1040, y), v + " МЛРД €", font=font(HEAD, 40), fill=(40, 38, 36), anchor="ra")
    if t > 3.4:
        k = ease_out_expo(seg(t, 3.4, 3.8)); d.rectangle([x0 + 20, y0 + 560, x0 + 20 + 1040 * k, y0 + 660], fill=RED); d.text((x0 + 40, y0 + 610), "ИТОГО", font=font(HEAD, 54), fill=INK, anchor="lm"); d.text((x0 + 1040, y0 + 610), "90,0 МЛРД €", font=font(HEAD, 54), fill=INK, anchor="rm")
    if t > 4.2: kicker(d, "СУММЫ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

def k_dolg_schetchik(t, T):
    im, d = canvas("ГОСДОЛГ · СЧЁТЧИК"); v = 3.1e12 + t * 1.2e6 * 60; s = "{:,.0f}".format(v).replace(",", " ")
    d.text((W / 2, H * 0.48), s, font=font(HEAD, 150), fill=INK, anchor="mm"); d.text((W / 2, H * 0.64), "ГРИВЕН · ПРИРОСТ 1,2 МЛН В СЕКУНДУ · УСЛОВНО", font=font(HEAD, 40), fill=RED, anchor="mm")
    ph = (t * 1.0) % 1.0; d.rectangle([MX, H * 0.78, MX + (W - 2 * MX) * ph, H * 0.78 + 8], fill=RED)
    return im

KINDS = {"kurs_valyut": (k_kurs_valyut, 5.5), "barrel_cena": (k_barrel_cena, 5.0), "truba_gaz": (k_truba_gaz, 5.0), "zamok_sankcii": (k_zamok_sankcii, 5.5), "torty_byudzhet": (k_torty_byudzhet, 5.5),
         "vesy_import_eksport": (k_vesy_import_eksport, 5.0), "monety_padayut": (k_monety_padayut, 5.5), "birzha_svechi": (k_birzha_svechi, 5.5), "schet_na_oplatu": (k_schet_na_oplatu, 5.5), "dolg_schetchik": (k_dolg_schetchik, 5.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
