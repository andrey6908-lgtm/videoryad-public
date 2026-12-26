#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья Б — ЧИСЛА И ДОЛИ (10)."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, title, kicker)

def canvas(ttl): im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, ttl); return im, d

def k_tri_stolbika(t, T):
    im, d = canvas("ТРИ ВЕЛИЧИНЫ ОДНОЙ НОВОСТИ")
    data = [("ЗАЯВЛЕНО", 100, RED), ("НА КАРТЕ", 0, GREY), ("ОБЕЩАНО В ОКТЯБРЕ", 60, GOLD)]
    base = H * 0.80; k = ease_out(seg(t, 0.4, 3.0))
    for i, (lab, v, col) in enumerate(data):
        x = MX + 200 + i * 520; hh = 420 * (v / 100) * k
        d.rectangle([x, base - hh, x + 300, base], fill=col); d.text((x + 150, base - hh - 20), "%d КМ²" % round(v * k), font=font(HEAD, 64), fill=INK, anchor="md")
        d.text((x + 150, base + 20), lab, font=font(HEAD, 34), fill=GREY, anchor="mt")
    d.line([(MX, base), (W - MX, base)], fill=(60, 62, 70), width=4)
    if t > 3.4: kicker(d, "СТОЛБИКИ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

def k_kolco_doli(t, T):
    im, d = canvas("ДОЛЯ В КОЛЬЦЕ"); cx, cy, R = W * 0.35, H * 0.55, 300
    k = ease_out(seg(t, 0.4, 3.0)); dol = 0.08 * k
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(40, 42, 48), width=60)
    l = rgba(); ImageDraw.Draw(l).arc([cx - R, cy - R, cx + R, cy + R], start=-90, end=-90 + 360 * dol, fill=RED + (255,), width=60); im = over(im, l); d = ImageDraw.Draw(im)
    d.text((cx, cy), ("%.1f %%" % (dol * 100)).replace(".", ","), font=font(HEAD, 150), fill=INK, anchor="mm")
    d.text((W * 0.66, H * 0.45), "ДОНЕЦКАЯ ОБЛАСТЬ", font=font(HEAD, 54), fill=INK); d.text((W * 0.66, H * 0.53), "ПОД КОНТРОЛЕМ ВСУ", font=font(HEAD, 54), fill=RED); d.text((W * 0.66, H * 0.63), "ПО ОЦЕНКЕ ПУТИНА", font=font(HEAD, 34), fill=GREY)
    return im

def k_schetchik_deneg(t, T):
    im, d = canvas("СЧЁТ ЗА «ЛЮБУЮ ЦЕНУ»"); k = ease_out(seg(t, 0.3, 3.4)); val = 90.0 * k
    s = ("%.1f" % val).replace(".", ",")
    d.text((W / 2, H * 0.50), s, font=font(HEAD, 360), fill=INK, anchor="mm"); d.text((W / 2, H * 0.74), "МЛРД ЕВРО", font=font(HEAD, 80), fill=GOLD, anchor="mm")
    d.text((W / 2, H * 0.86), "ЗАЯВКА ЕВРОКОМИССИИ НА ПОДДЕРЖКУ КИЕВА · ЦИФРА УСЛОВНАЯ", font=font(HEAD, 32), fill=GREY, anchor="mm")
    for i in range(int(k * 20)):
        ph = (t * 0.8 + i * 0.37) % 1.0; x = MX + (W - 2 * MX) * ((i * 0.618) % 1.0); y = H * 0.2 + ph * H * 0.6
        d.text((x, y), "€", font=font(HEAD, 40), fill=(60, 62, 70), anchor="mm")
    return im

def k_termometr(t, T):
    im, d = canvas("ГРАДУС ОТВЕТА"); x = W * 0.25; y0, y1 = H * 0.22, H * 0.82; k = ease_out(seg(t, 0.4, 3.2)); lvl = 0.78 * k
    d.rounded_rectangle([x - 50, y0, x + 50, y1], radius=50, fill=(36, 38, 44)); d.ellipse([x - 90, y1 - 60, x + 90, y1 + 120], fill=(36, 38, 44))
    yy = y1 - (y1 - y0) * lvl; d.rounded_rectangle([x - 30, yy, x + 30, y1 + 40], radius=30, fill=RED); d.ellipse([x - 70, y1 - 40, x + 70, y1 + 100], fill=RED)
    for i in range(0, 11):
        ty = y1 - (y1 - y0) * i / 10; d.line([(x + 60, ty), (x + 90, ty)], fill=GREY, width=3)
    por = y1 - (y1 - y0) * 0.6; d.line([(x - 110, por), (x + 110, por)], fill=GOLD, width=5); d.text((x + 130, por), "ПОРОГ: УЛЬТИМАТУМ", font=font(HEAD, 32), fill=GOLD, anchor="lm")
    d.text((W * 0.62, H * 0.40), "СИБИГА — О ПУТИНЕ", font=font(HEAD, 54), fill=INK); d.text((W * 0.62, H * 0.50), "«ВЕЧНАЯ ЛОЖЬ» · ТРИБУНАЛ · 2027", font=font(HEAD, 44), fill=RED)
    if lvl > 0.6 and t > 2.6: d.text((W * 0.62, H * 0.62), "ВЫШЕ ПОРОГА ПЕРЕГОВОРОВ", font=font(HEAD, 40), fill=GOLD)
    return im

def k_bylo_stalo(t, T):
    im, d = canvas("БЫЛО — СТАЛО"); k = ease_io(seg(t, 0.6, 3.0))
    d.text((W * 0.24, H * 0.50), "ЗАВЕРШЕНА", font=font(HEAD, 96), fill=tuple(int(c * (1 - 0.6 * k)) for c in INK), anchor="mm"); d.text((W * 0.24, H * 0.64), "ОКТЯБРЬ", font=font(HEAD, 40), fill=GREY, anchor="mm")
    if k > 0.3:
        kk = ease_out_expo(seg(t, 1.6, 2.2)); d.text((W * 0.76, H * 0.50), "ВОЗОБНОВЛЕНА", font=font(HEAD, int(96 * kk) + 1), fill=RED, anchor="mm"); d.text((W * 0.76, H * 0.64), "ДЕКАБРЬ", font=font(HEAD, 40), fill=RED, anchor="mm")
    ax0, ax1 = W * 0.445, W * 0.445 + (W * 0.09) * k; y = H * 0.50
    d.line([(ax0, y), (ax1, y)], fill=GOLD, width=10); d.polygon([(ax1, y - 24), (ax1 + 30, y), (ax1, y + 24)], fill=GOLD)
    if t > 3.6: kicker(d, "ОДНА ОПЕРАЦИЯ, ДВА СТАТУСА, ДВА МЕСЯЦА", fill=INK)
    return im

def k_lestnica_etapov(t, T):
    im, d = canvas("ЛЕСТНИЦА ЭТАПОВ"); steps = ["ПРЕКРАЩЕНИЕ ОГНЯ", "ПЕРЕГОВОРЫ", "СОГЛАШЕНИЕ", "ПОДПИСЬ", "ИСПОЛНЕНИЕ"]
    for i, s in enumerate(steps):
        k = ease_out_expo(seg(t, 0.4 + i * 0.7, 0.9 + i * 0.7))
        if k <= 0: continue
        x = MX + i * 330; y = H * 0.78 - i * 100; col = GREY if i < 3 else (GOLD if i == 3 else RED)
        d.rectangle([x, y - 60 * k, x + 320, H * 0.85], fill=(40, 42, 48)); d.rectangle([x, y - 60 * k, x + 320, y - 60 * k + 14], fill=col)
        text_fit(d, (x + 160, y - 60 * k + 50), s if i < 4 else s + " ?", HEAD, 34, 300, INK, anchor="mm")
    if t > 4.2: kicker(d, "ПОСЛЕДНЯЯ СТУПЕНЬ — ТА, КОТОРУЮ ОТМЕНЯЕТ СЛЕДУЮЩАЯ ВЛАСТЬ", fill=INK)
    return im

def k_obratny_otschet(t, T):
    im, d = canvas("ДО ЗАПУСКА ТРИБУНАЛА"); total = 370; n = total - int(total * ease_io(seg(t, 0.3, 3.4)) * 0.0) - int(ease_out(seg(t, 0.3, 3.4)) * 5)
    d.text((W / 2, H * 0.48), "%d" % n, font=font(HEAD, 400), fill=INK, anchor="mm"); d.text((W / 2, H * 0.72), "ДНЕЙ", font=font(HEAD, 80), fill=RED, anchor="mm")
    d.text((W / 2, H * 0.86), "1 ЯНВАРЯ 2027 · ПО ПЛАНУ СИБИГИ · СЧЁТ УСЛОВНЫЙ", font=font(HEAD, 32), fill=GREY, anchor="mm")
    ph = (t * 1.0) % 1.0; d.rectangle([MX, H * 0.90, MX + (W - 2 * MX) * ph, H * 0.90 + 6], fill=(60, 62, 70))
    return im

def k_stopka_kupyur(t, T):
    im, d = canvas("СКОЛЬКО ЭТО ДЕНЕГ"); k = ease_out(seg(t, 0.4, 3.4)); n = int(18 * k)
    for i in range(n):
        y = H * 0.80 - i * 26; x = W * 0.25 + (i % 2) * 6
        d.rounded_rectangle([x, y - 40, x + 420, y], radius=8, fill=(60, 110, 80) if i % 2 == 0 else (52, 96, 70), outline=(30, 60, 40)); d.ellipse([x + 180, y - 34, x + 240, y - 6], outline=(140, 190, 150), width=3)
    d.text((W * 0.62, H * 0.45), "%d МЛРД" % int(90 * k), font=font(HEAD, 160), fill=INK); d.text((W * 0.62, H * 0.63), "ЕВРО ИЗ БЮДЖЕТОВ ЕС", font=font(HEAD, 44), fill=GOLD)
    if t > 3.6: kicker(d, "ПАЧКИ УСЛОВНЫЕ — ПРОТОТИП МАСШТАБА", fill=GREY)
    return im

def k_masshtab_kletki(t, T):
    im, d = canvas("СТО КВАДРАТНЫХ КИЛОМЕТРОВ — ЭТО СКОЛЬКО"); k = ease_io(seg(t, 0.4, 3.4)); n = int(100 * k)
    x0, y0, s = W * 0.12, H * 0.22, 56
    for i in range(100):
        r, c = divmod(i, 10); x, y = x0 + c * s, y0 + r * s; col = RED if i < n else (36, 38, 44)
        d.rectangle([x + 2, y + 2, x + s - 2, y + s - 2], fill=col)
    d.text((x0 + s * 10 + 80, H * 0.40), "КВАДРАТ 10 × 10 КМ", font=font(HEAD, 60), fill=INK); d.text((x0 + s * 10 + 80, H * 0.50), "%d КМ²" % n, font=font(HEAD, 120), fill=RED)
    d.text((x0 + s * 10 + 80, H * 0.66), "ТАКОЕ ВИДНО НА КАРТЕ БЕЗ ЛУПЫ", font=font(HEAD, 36), fill=GREY)
    return im

def k_sto_chelovek(t, T):
    im, d = canvas("ИЗ СТА ЖИТЕЛЕЙ"); k = ease_io(seg(t, 0.4, 3.4)); n = int(35 * k)
    x0, y0, sx, sy = W * 0.08, H * 0.20, 76, 150
    for i in range(100):
        r, c = divmod(i, 20); x, y = x0 + c * sx, y0 + r * sy; col = RED if i < n else (50, 52, 58)
        d.ellipse([x + 18, y, x + 46, y + 28], fill=col); d.rounded_rectangle([x + 10, y + 34, x + 54, y + 110], radius=14, fill=col)
    d.text((W - MX, H * 0.86), "%d ИЗ 100 УЖЕ УЕХАЛИ · ЦИФРА УСЛОВНАЯ" % n, font=font(HEAD, 44), fill=INK, anchor="rm")
    return im

KINDS = {"tri_stolbika": (k_tri_stolbika, 5.5), "kolco_doli": (k_kolco_doli, 5.0), "schetchik_deneg": (k_schetchik_deneg, 5.5), "termometr": (k_termometr, 5.5), "bylo_stalo": (k_bylo_stalo, 5.5),
         "lestnica_etapov": (k_lestnica_etapov, 6.0), "obratny_otschet": (k_obratny_otschet, 5.0), "stopka_kupyur": (k_stopka_kupyur, 5.5), "masshtab_kletki": (k_masshtab_kletki, 5.0), "sto_chelovek": (k_sto_chelovek, 5.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
