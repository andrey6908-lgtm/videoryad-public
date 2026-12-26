#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья Е — ОТКРЫВАШКИ ПЕРВОЙ МИНУТЫ (10). Первые секунды ролика: вопрос, срок, масштаб."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, Okno, draw_country, title, kicker, polys)
def canvas(): return Image.new("RGBA", (W, H), BG + (255,))
def siluet(d, x, y, h=300, col=(60, 62, 70), k=1.0):
    r = h * 0.17 * k; d.ellipse([x - r, y - h * 0.5 * k, x + r, y - h * 0.5 * k + 2 * r], fill=col); d.rounded_rectangle([x - h * 0.32 * k, y - h * 0.5 * k + 2 * r + 12, x + h * 0.32 * k, y + h * 0.5 * k], radius=int(h * 0.12), fill=col)

def k_vopros_tri_podzagolovka(t, T):
    im = canvas(); d = ImageDraw.Draw(im); k = ease_out_expo(seg(t, 0.2, 0.8))
    text_fit(d, (MX, H * 0.22 + (1 - k) * 60), "КТО ПОДПИШЕТ ВЕЧНЫЙ МИР?", HEAD, 120, W - 2 * MX, INK)
    for i, (s, col) in enumerate((("ПУТИН: ПОЛНОМОЧИЯ ЗЕЛЕНСКОГО ИСТЕКЛИ", RED), ("КИЕВ: СУД И КОМПЕНСАЦИИ В 2027", BLUE), ("ЗАПОРОЖЬЕ: ОДНА ДОРОГА НА ВЫЕЗД", GOLD))):
        kk = ease_out_expo(seg(t, 1.2 + i * 0.6, 1.7 + i * 0.6))
        if kk <= 0: continue
        y = H * 0.48 + i * 120; d.rectangle([MX, y, MX + 14, y + 70], fill=col); text_fit(d, (MX + 40 + (1 - kk) * 60, y + 10), s, HEAD, 52, W - 2 * MX - 60, (INK[0], INK[1], INK[2]))
    return im

def k_pesochnye_chasy(t, T):
    im = canvas(); d = ImageDraw.Draw(im); cx, cy = W * 0.28, H * 0.52; k = ease_io(seg(t, 0.3, T - 0.5))
    d.polygon([(cx - 160, cy - 260), (cx + 160, cy - 260), (cx + 10, cy), (cx + 160, cy + 260), (cx - 160, cy + 260), (cx - 10, cy)], outline=INK, width=8)
    top = Image.new("L", (W, H), 0); ImageDraw.Draw(top).polygon([(cx - 150, cy - 250 + (500 * 0.5 * k)), (cx + 150, cy - 250 + (500 * 0.5 * k)), (cx, cy - 6)], fill=255)
    sand = Image.new("RGBA", (W, H), GOLD + (255,)); sand.putalpha(top); im = over(im, sand)
    bot = Image.new("L", (W, H), 0); hb = 240 * k; ImageDraw.Draw(bot).polygon([(cx - 150 * k, cy + 250), (cx + 150 * k, cy + 250), (cx, cy + 250 - hb)], fill=255); sand2 = Image.new("RGBA", (W, H), GOLD + (255,)); sand2.putalpha(bot); im = over(im, sand2)
    d = ImageDraw.Draw(im); d.line([(cx, cy), (cx, cy + 250 - hb)], fill=GOLD, width=4)
    d.text((W * 0.50, H * 0.34), "ПЕРЕГОВОРЫ", font=font(HEAD, 70), fill=INK); d.text((W * 0.50, H * 0.43), "ГОДЫ", font=font(HEAD, 50), fill=BLUE)
    d.text((W * 0.50, H * 0.58), "ДОРОГА ИЗ ГОРОДА", font=font(HEAD, 70), fill=INK); d.text((W * 0.50, H * 0.67), "ЧАСЫ", font=font(HEAD, 50), fill=RED)
    return im

def k_tri_zuma(t, T):
    im = canvas(); ph = seg(t, 0, T)
    if ph < 0.34: ok = Okno(-15.0, 60.0, 30.0, 72.0); hot = None
    elif ph < 0.67: ok = Okno(21.0, 41.5, 43.5, 53.5); hot = "Ukraine"
    else: ok = Okno(34.4, 35.9, 47.3, 48.3); hot = "Ukraine"
    lay = rgba()
    for a in ("Ukraine", "Russia", "Belarus", "Poland", "Moldova", "Romania", "Germany", "France", "Turkey", "Finland", "Sweden", "Norway", "United Kingdom", "Italy", "Spain", "Hungary", "Slovakia", "Bulgaria", "Greece"): draw_country(lay, ok, a, (30, 32, 38, 255), (50, 52, 60, 255), 1)
    if hot: draw_country(lay, ok, hot, (44, 46, 54, 255), (110, 112, 120, 255), 2)
    im = over(im, lay); d = ImageDraw.Draw(im); x, y = ok.xy(35.14, 47.84)
    if ph >= 0.67:
        for i in range(3):
            p = ((t * 0.7) + i / 3) % 1.0; r = 20 + 120 * p; l = rgba(); ImageDraw.Draw(l).ellipse([x - r, y - r, x + r, y + r], outline=RED + (int(220 * (1 - p)),), width=5); im = over(im, l)
        d = ImageDraw.Draw(im); d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=RED); d.text((x + 24, y - 30), "ЗАПОРОЖЬЕ", font=font(HEAD, 60), fill=INK)
    else:
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED)
    lab = ("ЕВРОПА", "УКРАИНА", "ЗАПОРОЖЬЕ")[0 if ph < 0.34 else (1 if ph < 0.67 else 2)]; d.text((W - MX, MY), lab, font=font(HEAD, 54), fill=GREY, anchor="ra")
    kk = 1 - abs((ph * 3) % 1.0 - 0.0) if False else 1.0
    return im

def k_dva_slova_razlom(t, T):
    im = canvas(); d = ImageDraw.Draw(im); k = ease_out_expo(seg(t, 0.2, 0.7)); k2 = ease_io(seg(t, 1.6, 2.6)); sh = 90 * k2
    f = font(HEAD, 200)
    d.text((W / 2 - sh, H * 0.38 - sh * 0.3), "ВЕЧНЫЙ", font=f, fill=INK, anchor="mm"); d.text((W / 2 + sh, H * 0.64 + sh * 0.3), "ВРЕМЕННЫЙ", font=f, fill=RED, anchor="mm")
    if k2 > 0:
        pts = [(W * 0.1 + i * W * 0.08, H * 0.51 + random.Random(i).uniform(-30, 30) * k2) for i in range(12)]; n = max(2, int(len(pts) * k2)); d.line(pts[:n], fill=GOLD, width=8, joint="curve")
    if t > 3.2: d.text((W / 2, H * 0.90), "МИР, КОТОРЫЙ ОТМЕНИТ СЛЕДУЮЩАЯ ВЛАСТЬ", font=font(HEAD, 40), fill=GREY, anchor="mm")
    return im

def k_pustaya_ramka(t, T):
    im = canvas(); d = ImageDraw.Draw(im); k = ease_out(seg(t, 0.2, 0.8)); bw, bh = W * 0.62 * k, H * 0.62 * k; cx, cy = W / 2, H * 0.5
    d.rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], outline=INK, width=6)
    for sx in (-1, 1):
        for sy in (-1, 1): x, y = cx + sx * bw / 2, cy + sy * bh / 2; d.line([(x, y), (x - sx * 60, y)], fill=GOLD, width=12); d.line([(x, y), (x, y - sy * 60)], fill=GOLD, width=12)
    if int(t * 2) % 2 == 0 and t > 0.8: d.ellipse([cx - bw / 2 + 30, cy - bh / 2 + 30, cx - bw / 2 + 50, cy - bh / 2 + 50], fill=RED)
    n = int(len("КАДРА НЕТ. ЕСТЬ ВОПРОС.") * ease_io(seg(t, 1.0, 2.6))); d.text((cx, cy - 40), "КАДРА НЕТ. ЕСТЬ ВОПРОС."[:n], font=font(HEAD, 80), fill=INK, anchor="mm")
    if t > 2.8: text_fit(d, (cx, cy + 60), "КТО ПОДПИШЕТ МИР И НАДОЛГО ЛИ?", HEAD, 50, bw - 80, GOLD, anchor="mm")
    return im

def k_tri_fakta_kaskad(t, T):
    im = canvas(); d = ImageDraw.Draw(im); facts = (("8 %", "ДНР ПОД КОНТРОЛЕМ ВСУ", RED), ("4 КМ", "ОТ ДРУЖКОВКИ ДО КРАМАТОРСКА", GOLD), ("1 000", "ЧЕЛОВЕК ЖДУТ АВТОБУСЫ В ЗАПОРОЖЬЕ", BLUE))
    for i, (num, lab, col) in enumerate(facts):
        k = ease_out_expo(seg(t, 0.3 + i * 0.7, 0.9 + i * 0.7))
        if k <= 0: continue
        x = MX + i * 60; y = H * 0.22 + i * 230 - (1 - k) * 400; w = W - 2 * MX - i * 60
        plate(d, [x, y, x + w, y + 190], (28, 30, 36, 255), 14); d.rectangle([x, y, x + 16, y + 190], fill=col)
        d.text((x + 50, y + 95), num, font=font(HEAD, 120), fill=INK, anchor="lm"); text_fit(d, (x + 480, y + 95), lab, HEAD, 50, w - 520, col, anchor="lm")
    return im

def k_otschet_do_sobytiya(t, T):
    im = canvas(); d = ImageDraw.Draw(im)
    if t < 3.0:
        n = 3 - int(t); k = ease_out_expo((t % 1.0) / 0.4 if (t % 1.0) < 0.4 else 1.0); f = font(HEAD, int(600 * (1.5 - 0.5 * k)))
        for i in range(2):
            p = ((t % 1.0)); r = 200 + 500 * p; l = rgba(); ImageDraw.Draw(l).ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], outline=RED + (int(200 * (1 - p)),), width=6); im = over(im, l)
        d = ImageDraw.Draw(im); d.text((W / 2, H / 2), "%d" % n, font=f, fill=INK, anchor="mm")
    else:
        k = ease_out_expo(seg(t, 3.0, 3.5)); text_fit(d, (W / 2, H * 0.46), "ПЕРЕВОД С ДИПЛОМАТИЧЕСКОГО", HEAD, int(110 * k) + 1, W - 2 * MX, INK, anchor="mm")
        if t > 3.6: text_fit(d, (W / 2, H * 0.60), "ВЕЧНЫЙ МИР И ОДНА ДОРОГА ИЗ ЗАПОРОЖЬЯ", HEAD, 56, W - 2 * MX, GOLD, anchor="mm")
    return im

def k_zagolovok_izdaniya(t, T):
    im = canvas(); d = ImageDraw.Draw(im); k = ease_out_expo(seg(t, 0.2, 0.7))
    d.text((MX, H * 0.22), "THE JERUSALEM POST", font=font(HEAD, int(60 * k) + 1), fill=GREY); d.text((W - MX, H * 0.22), "25.12.2026", font=font(HEAD, int(44 * k) + 1), fill=GREY, anchor="ra")
    d.line([(MX, H * 0.31), (W - MX, H * 0.31)], fill=(60, 62, 70), width=3)
    head = "ЕВРЕЙСКАЯ ОБЩИНА ЗАПОРОЖЬЯ ГОТОВИТ ЭКСТРЕННУЮ ЭВАКУАЦИЮ"; n = int(len(head) * ease_io(seg(t, 0.8, 3.2))); f = font(HEAD, 96)
    words = head[:n].split(" "); lines, cur = [], ""
    for w in words:
        tr = (cur + " " + w).strip()
        if d.textlength(tr, font=f) > W - 2 * MX and cur: lines.append(cur); cur = w
        else: cur = tr
    if cur: lines.append(cur)
    for i, l in enumerate(lines[:3]): d.text((MX, H * 0.36 + i * 120), l, font=f, fill=INK)
    if n >= len(head):
        ku = ease_io(seg(t, 3.3, 3.9)); y = H * 0.36 + len(lines) * 120 + 10; d.line([(MX, y), (MX + (W - 2 * MX) * ku, y)], fill=RED, width=10)
    return im

def k_karta_fon_vopros(t, T):
    im = canvas(); ok = Okno(21.0, 41.5, 43.5, 53.5); lay = rgba()
    for a in ("Russia", "Belarus", "Poland", "Moldova", "Romania", "Hungary", "Slovakia", "Turkey"): draw_country(lay, ok, a, (24, 26, 31, 255), (36, 38, 44, 255), 1)
    draw_country(lay, ok, "Ukraine", (34, 36, 44, 255), (70, 72, 82, 255), 2); im = over(im, lay); d = ImageDraw.Draw(im)
    x, y = ok.xy(35.14, 47.84)
    for i in range(3):
        p = ((t * 0.6) + i / 3) % 1.0; r = 14 + 90 * p; l = rgba(); ImageDraw.Draw(l).ellipse([x - r, y - r, x + r, y + r], outline=RED + (int(200 * (1 - p)),), width=4); im = over(im, l)
    d = ImageDraw.Draw(im); k = ease_out_expo(seg(t, 0.4, 1.0)); im = over(im, Image.new("RGBA", (W, H), (0, 0, 0, int(110 * k)))); d = ImageDraw.Draw(im)
    text_fit(d, (MX, H * 0.30), "УСПЕЕТ ЛИ СЕМЬЯ", HEAD, int(130 * k) + 1, W - 2 * MX, INK); text_fit(d, (MX, H * 0.46), "ВЫЕХАТЬ ИЗ ЗАПОРОЖЬЯ,", HEAD, int(130 * k) + 1, W - 2 * MX, INK)
    text_fit(d, (MX, H * 0.62), "ПОКА ПОДПИСЫВАЮТ «ВЕЧНЫЙ МИР»?", HEAD, int(130 * k) + 1, W - 2 * MX, GOLD)
    return im

def k_siluety_i_vopros(t, T):
    im = canvas(); d = ImageDraw.Draw(im); sides = (("КИЕВ", W * 0.22, BLUE), ("ВАШИНГТОН", W * 0.5, GOLD), ("МОСКВА", W * 0.78, RED))
    for i, (nm, x, col) in enumerate(sides):
        k = ease_out(seg(t, 0.2 + i * 0.4, 0.7 + i * 0.4))
        if k <= 0: continue
        siluet(d, x, H * 0.48, 320, col, k); d.text((x, H * 0.76), nm, font=font(HEAD, 44), fill=INK, anchor="mm")
    k2 = ease_out_expo(seg(t, 1.8, 2.3))
    for x in (W * 0.36, W * 0.64):
        if k2 > 0: d.text((x, H * 0.40), "?", font=font(HEAD, int(160 * k2) + 1), fill=GOLD, anchor="mm")
    if t > 2.8: text_fit(d, (W / 2, H * 0.90), "ТРИ СТОЛИЦЫ ГОВОРЯТ О МИРЕ — КАЖДАЯ О СВОЁМ", HEAD, 50, W - 2 * MX, INK, anchor="mm")
    return im

KINDS = {"vopros_tri_podzagolovka": (k_vopros_tri_podzagolovka, 5.0), "pesochnye_chasy": (k_pesochnye_chasy, 5.5), "tri_zuma": (k_tri_zuma, 6.0), "dva_slova_razlom": (k_dva_slova_razlom, 5.0), "pustaya_ramka": (k_pustaya_ramka, 5.0),
         "tri_fakta_kaskad": (k_tri_fakta_kaskad, 5.0), "otschet_do_sobytiya": (k_otschet_do_sobytiya, 5.5), "zagolovok_izdaniya": (k_zagolovok_izdaniya, 5.5), "karta_fon_vopros": (k_karta_fon_vopros, 5.0), "siluety_i_vopros": (k_siluety_i_vopros, 5.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
