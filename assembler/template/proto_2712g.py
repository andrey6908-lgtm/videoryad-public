#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья Ж — ВОЕННАЯ СХЕМА без фото техники (10)."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, Okno, draw_country, glow_line, title, kicker)
def base(ok, hot="Ukraine"):
    im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    for a in ("Ukraine", "Russia", "Belarus", "Poland", "Moldova", "Romania", "Turkey", "Hungary", "Slovakia", "Bulgaria", "Georgia"): draw_country(lay, ok, a, (30, 32, 38, 255), (50, 52, 60, 255), 1)
    if hot: draw_country(lay, ok, hot, (42, 44, 52, 255), (100, 102, 110, 255), 2)
    return over(im, lay)

def k_kupol_pvo(t, T):
    ok = Okno(28.5, 32.6, 49.4, 51.4); im = base(ok); d = ImageDraw.Draw(im); cx, cy = ok.xy(30.52, 50.45); k = ease_out(seg(t, 0.4, 2.4)); R = 420 * k
    l = rgba(); dl = ImageDraw.Draw(l); dl.pieslice([cx - R, cy - R, cx + R, cy + R], start=180, end=360, fill=TEAL + (40,), outline=TEAL + (220,), width=5); im = over(im, l); d = ImageDraw.Draw(im)
    rnd = random.Random(3); sbito = 0
    for i in range(9):
        ang = math.radians(200 + i * 16); start = (cx + 900 * math.cos(ang), cy + 900 * math.sin(ang)); p = clamp((t - 0.8 - i * 0.25) / 2.2)
        if p <= 0: continue
        x, y = start[0] + (cx - start[0]) * p, start[1] + (cy - start[1]) * p; dist = math.hypot(x - cx, y - cy)
        if dist <= R and i % 3 != 0: sbito += 1; d.text((x, y), "×", font=font(HEAD, 44), fill=GOLD, anchor="mm")
        else: d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=RED)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=INK); d.text((cx + 20, cy + 10), "КИЕВ", font=font(HEAD, 40), fill=INK)
    d.text((W - MX, H * 0.30), "СБИТО %d" % sbito, font=font(HEAD, 80), fill=TEAL, anchor="rm"); title(d, "КУПОЛ ПЕРЕХВАТА · СХЕМА")
    if t > 3.6: kicker(d, "ЦИФРЫ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

def k_traektoriya_rakety(t, T):
    ok = Okno(29.0, 40.0, 45.0, 52.0); im = base(ok); d = ImageDraw.Draw(im); a = ok.xy(39.7, 47.2); b = ok.xy(30.52, 50.45); k = ease_io(seg(t, 0.4, 3.0))
    pts = []
    for i in range(0, int(80 * k) + 1):
        u = i / 80; pts.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - math.sin(u * math.pi) * 260))
    l = rgba(); glow_line(l, pts, RED, 5); im = over(im, l); d = ImageDraw.Draw(im)
    if pts: d.ellipse([pts[-1][0] - 10, pts[-1][1] - 10, pts[-1][0] + 10, pts[-1][1] + 10], fill=INK)
    d.text((a[0], a[1] + 30), "ПУСК · 05:12", font=font(HEAD, 34), fill=GREY, anchor="mm"); d.text((b[0], b[1] + 34), "КИЕВ", font=font(HEAD, 40), fill=INK, anchor="mm")
    d.text((W - MX, H * 0.86), "ПОДЛЁТ %d МИН" % int(12 * k), font=font(HEAD, 70), fill=RED, anchor="rm"); title(d, "ТРАЕКТОРИЯ · СХЕМА")
    return im

def k_roy_dronov(t, T):
    ok = Okno(30.0, 40.5, 45.5, 51.5); im = base(ok); d = ImageDraw.Draw(im); rnd = random.Random(7); k = seg(t, 0.3, 4.0); total, sb = 0, 0
    for i in range(60):
        x0, y0 = W * 0.92 + rnd.uniform(-40, 40), H * (0.3 + rnd.uniform(0, 0.5)); x1, y1 = W * 0.18 + rnd.uniform(-60, 60), H * (0.35 + rnd.uniform(0, 0.3)); p = clamp(k * 1.3 - rnd.uniform(0, 0.3))
        if p <= 0: continue
        total += 1; x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p + math.sin(t * 5 + i) * 6
        if p > 0.6 and i % 4: sb += 1; d.text((x, y), "×", font=font(HEAD, 30), fill=GOLD, anchor="mm")
        else: d.polygon([(x, y - 7), (x + 8, y + 6), (x - 8, y + 6)], fill=RED)
    d.text((MX, H * 0.86), "В ВОЗДУХЕ %d · СБИТО %d" % (total - sb, sb), font=font(HEAD, 60), fill=INK); title(d, "РОЙ · СХЕМА")
    if t > 4.2: kicker(d, "ЦИФРЫ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

def k_zona_bezopasnosti(t, T):
    ok = Okno(33.0, 39.5, 49.5, 52.4); im = base(ok); d = ImageDraw.Draw(im); k = ease_io(seg(t, 0.5, 3.0))
    gr = [(34.0, 51.9), (35.0, 51.6), (36.0, 51.1), (37.0, 50.7), (38.0, 50.3), (39.2, 50.0)]
    pts = [ok.xy(*p) for p in gr]; depth = 90 * k; poly = pts + [(x + depth * 0.4, y + depth) for x, y in reversed(pts)]
    l = rgba(); ImageDraw.Draw(l).polygon(poly, fill=RED + (70,)); im = over(im, l); d = ImageDraw.Draw(im); d.line(pts, fill=RED, width=6, joint="curve")
    d.text((pts[2][0] + 20, pts[2][1] + depth + 30), "ГЛУБИНА %d КМ" % int(30 * k), font=font(HEAD, 50), fill=RED)
    for nm, lo, la in (("СУМЫ", 34.8, 50.9), ("ХАРЬКОВ", 36.23, 49.99)):
        x, y = ok.xy(lo, la); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK); d.text((x + 16, y - 18), nm, font=font(HEAD, 34), fill=INK)
    title(d, "«ЗОНА БЕЗОПАСНОСТИ» ВДОЛЬ ГРАНИЦЫ · СХЕМА")
    if t > 3.4: kicker(d, "ГЛУБИНА УСЛОВНАЯ — ПРОТОТИП", fill=GREY)
    return im

def k_okop_liniya(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ТРИ ЭШЕЛОНА ОБОРОНЫ · СХЕМА")
    for i, (lab, col) in enumerate((("ПЕРЕДОВАЯ", RED), ("ВТОРАЯ ЛИНИЯ", GOLD), ("ТЫЛОВАЯ", TEAL))):
        k = ease_io(seg(t, 0.4 + i * 0.9, 1.4 + i * 0.9))
        if k <= 0: continue
        x = W * (0.30 + i * 0.18); pts = [(x + math.sin(j * 0.9) * 20, H * 0.22 + (H * 0.6) * j / 20) for j in range(0, int(20 * k) + 1)]
        if len(pts) > 1: d.line(pts, fill=col, width=10, joint="curve")
        for j in range(0, int(20 * k), 3): px, py = pts[j]; d.line([(px - 14, py), (px + 14, py)], fill=col, width=4)
        if k >= 1: d.text((x, H * 0.86), lab, font=font(HEAD, 32), fill=col, anchor="mm")
    k3 = ease_io(seg(t, 3.4, 4.2))
    if k3 > 0: d.line([(W * 0.30, H * 0.14), (W * 0.30 + W * 0.36 * k3, H * 0.14)], fill=INK, width=4); d.text((W * 0.48, H * 0.10), "ГЛУБИНА %d КМ" % int(25 * k3), font=font(HEAD, 40), fill=INK, anchor="mm")
    d.text((MX, H * 0.5), "ПРОТИВНИК", font=font(HEAD, 40), fill=RED, anchor="lm"); d.text((W - MX, H * 0.5), "ТЫЛ", font=font(HEAD, 40), fill=TEAL, anchor="rm")
    return im

def k_korabl_siluet(t, T):
    ok = Okno(27.0, 42.0, 40.5, 47.5); im = base(ok, None); d = ImageDraw.Draw(im); ports = [("СЕВАСТОПОЛЬ", 33.52, 44.6), ("НОВОРОССИЙСК", 37.77, 44.72)]
    for nm, lo, la in ports: x, y = ok.xy(lo, la); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK); d.text((x, y - 36), nm, font=font(HEAD, 32), fill=INK, anchor="mm")
    for i, (lo, la, ang) in enumerate(((33.52, 44.6, 200), (33.52, 44.6, 230), (37.77, 44.72, 215))):
        k = ease_io(seg(t, 0.6 + i * 0.5, 3.6 + i * 0.5)); x0, y0 = ok.xy(lo, la); x, y = x0 + 420 * k * math.cos(math.radians(ang)), y0 - 420 * k * math.sin(math.radians(ang))
        for j in range(0, int(40 * k), 2): u = j / 40; d.ellipse([x0 + (x - x0) * u / k - 3 if k else 0, y0 + (y - y0) * u / k - 3 if k else 0, x0 + (x - x0) * u / k + 3 if k else 0, y0 + (y - y0) * u / k + 3 if k else 0], fill=GREY) if k > 0 else None
        d.polygon([(x - 40, y), (x + 40, y), (x + 28, y + 14), (x - 28, y + 14)], fill=RED); d.rectangle([x - 10, y - 16, x + 10, y], fill=RED)
    title(d, "ВЫХОД КОРАБЛЕЙ · СХЕМА")
    if t > 3.6: kicker(d, "КУРСЫ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

def k_aerodrom_tochki(t, T):
    ok = Okno(29.0, 42.0, 44.5, 53.0); im = base(ok, None); d = ImageDraw.Draw(im)
    af = [("ЭНГЕЛЬС", 46.2, 51.48, True), ("МОРОЗОВСК", 41.8, 48.3, False), ("БЕЛБЕК", 33.57, 44.69, False), ("ВОРОНЕЖ", 39.2, 51.6, False)]
    for i, (nm, lo, la, hot) in enumerate(af):
        k = ease_out(seg(t, 0.4 + i * 0.5, 0.9 + i * 0.5))
        if k <= 0: continue
        x, y = ok.xy(lo, la); x = clamp(x, MX + 180, W - MX - 180); y = clamp(y, MY + 180, H - MY - 180); col = GOLD if hot and t > 2.8 else GREY
        d.rectangle([x - 22 * k, y - 6, x + 22 * k, y + 6], fill=col); d.rectangle([x - 6, y - 22 * k, x + 6, y + 22 * k], fill=col)
        r = 160 * k; l = rgba(); ImageDraw.Draw(l).ellipse([x - r, y - r, x + r, y + r], outline=col + (120,), width=2); im = over(im, l); d = ImageDraw.Draw(im)
        d.text((x, y + 40), nm, font=font(HEAD, 30), fill=col, anchor="mm")
    title(d, "АЭРОДРОМЫ · СХЕМА")
    if t > 3.6: kicker(d, "ПОДСВЕЧЕН НАЗВАННЫЙ В ТЕКСТЕ", fill=INK)
    return im

def k_poteri_shkala(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "ДВА ЗАЯВЛЕНИЯ ОБ ОДНОМ"); k = ease_out(seg(t, 0.5, 3.0))
    rows = (("КИЕВ ЗАЯВЛЯЕТ", 100, BLUE, H * 0.38), ("МОСКВА ЗАЯВЛЯЕТ", 0, RED, H * 0.62))
    for lab, v, col, y in rows:
        d.text((MX, y - 70), lab, font=font(HEAD, 40), fill=col); d.rectangle([MX, y - 14, W - MX, y + 14], fill=(36, 38, 44)); d.rectangle([MX, y - 14, MX + (W - 2 * MX) * (v / 100) * k, y + 14], fill=col)
        d.text((W - MX, y - 70), "%d КМ²" % int(v * k), font=font(HEAD, 40), fill=col, anchor="ra")
    if k >= 1: d.text((W / 2, H * 0.80), "РАЗРЫВ — 100 %", font=font(HEAD, 70), fill=GOLD, anchor="mm")
    return im

def k_brigada_sostav(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im); title(d, "У БРИГАДЫ ОДИН СОСТАВ"); k = ease_io(seg(t, 1.2, 3.2))
    secs = [("СЛАВЯНСК", W * 0.25), ("КРАМАТОРСК", W * 0.5), ("ДРУГОЙ УЧАСТОК", W * 0.75)]
    for nm, x in secs: d.rounded_rectangle([x - 180, H * 0.30, x + 180, H * 0.78], radius=14, outline=(70, 72, 82), width=3); d.text((x, H * 0.84), nm, font=font(HEAD, 34), fill=INK, anchor="mm")
    for i in range(6):
        sx = W * 0.75 + (-180 + 40 + (i % 3) * 110) + 50; sy = H * 0.36 + (i // 3) * 120 + 40; tx = W * 0.5 - 180 + 40 + (i % 3) * 110 + 50; ty = sy
        p = clamp(k * 1.4 - i * 0.08); x, y = sx + (tx - sx) * p, sy; d.rectangle([x - 40, y - 30, x + 40, y + 30], fill=BLUE if p < 1 else GOLD)
    if k >= 1 and int(t * 2) % 2 == 0: d.text((W * 0.75, H * 0.54), "ПУСТО", font=font(HEAD, 70), fill=RED, anchor="mm")
    if t > 3.6: kicker(d, "УЙДЁТ С УЧАСТКА — ЗАЩИЩАТЬ ЕГО СТАНЕТ НЕКОМУ", fill=INK)
    return im

def k_front_glubina(t, T):
    ok = Okno(36.6, 38.6, 48.0, 49.2); im = base(ok); d = ImageDraw.Draw(im); a = ok.xy(38.2, 48.45); b = ok.xy(37.55, 48.66); k = ease_io(seg(t, 0.5, 3.4))
    ex, ey = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; d.line([a, (ex, ey)], fill=RED, width=14)
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); d.polygon([(ex, ey), (ex - 40 * math.cos(ang - 0.5), ey - 40 * math.sin(ang - 0.5)), (ex - 40 * math.cos(ang + 0.5), ey - 40 * math.sin(ang + 0.5))], fill=RED)
    for i in range(0, 6):
        u = i / 5; px, py = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 60; d.line([(px, py - 10), (px, py + 10)], fill=INK, width=3)
        if u <= k + 0.01: d.text((px, py + 36), "%d" % (i * 9), font=font(HEAD, 26), fill=GREY, anchor="mm")
    d.text((W - MX, H * 0.78), "%d КМ ЗА %d ДНЕЙ" % (int(45 * k), int(60 * k)), font=font(HEAD, 70), fill=INK, anchor="rm")
    for nm, lo, la in (("КРАМАТОРСК", 37.58, 48.72), ("КОНСТАНТИНОВКА", 37.71, 48.53)):
        x, y = ok.xy(lo, la); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=INK); d.text((x - 16, y - 40), nm, font=font(HEAD, 30), fill=INK, anchor="ra")
    title(d, "ГЛУБИНА ПРОДВИЖЕНИЯ · СХЕМА")
    if t > 3.8: kicker(d, "ЦИФРЫ УСЛОВНЫЕ — ПРОТОТИП", fill=GREY)
    return im

KINDS = {"kupol_pvo": (k_kupol_pvo, 5.5), "traektoriya_rakety": (k_traektoriya_rakety, 5.0), "roy_dronov": (k_roy_dronov, 6.0), "zona_bezopasnosti": (k_zona_bezopasnosti, 5.0), "okop_liniya": (k_okop_liniya, 6.0),
         "korabl_siluet": (k_korabl_siluet, 5.5), "aerodrom_tochki": (k_aerodrom_tochki, 5.0), "poteri_shkala": (k_poteri_shkala, 5.0), "brigada_sostav": (k_brigada_sostav, 5.5), "front_glubina": (k_front_glubina, 5.5)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
