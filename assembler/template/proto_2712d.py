#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья Г — ПЕРСОНЫ БЕЗ СТОКА (10): силуэты, кресла, трибуны — ни одного чужого фото."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, BODY, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, title, kicker)

def canvas(ttl=""):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    if ttl: title(d, ttl)
    return im, d
def siluet(d, x, y, h=300, col=(60, 62, 70), k=1.0):
    if k <= 0.02: return
    r = h * 0.17 * k; d.ellipse([x - r, y - h * 0.5 * k, x + r, y - h * 0.5 * k + 2 * r], fill=col)
    d.rounded_rectangle([x - h * 0.32 * k, y - h * 0.5 * k + 2 * r + 12, x + h * 0.32 * k, y + h * 0.5 * k], radius=int(h * 0.12), fill=col)
def podpis(d, x, y, name, role, col=INK, size=40):
    d.text((x, y), name, font=font(HEAD, size), fill=col, anchor="mm"); d.text((x, y + size * 1.1), role, font=font(HEAD, int(size * 0.7)), fill=GREY, anchor="mm")

def k_siluet_rol_svyazi(t, T):
    im, d = canvas("КТО НА КОГО ВЛИЯЕТ"); cx, cy = W * 0.30, H * 0.52; siluet(d, cx, cy, 380, (70, 72, 82)); podpis(d, cx, cy + 250, "ГОССЕКРЕТАРЬ", "ПОСРЕДНИК")
    targets = [("КИЕВ", W * 0.70, H * 0.30, BLUE), ("МОСКВА", W * 0.78, H * 0.52, RED), ("БРЮССЕЛЬ", W * 0.70, H * 0.74, GOLD)]
    for i, (nm, x, y, col) in enumerate(targets):
        k = ease_io(seg(t, 0.6 + i * 0.7, 1.4 + i * 0.7))
        if k <= 0: continue
        ex, ey = cx + 140 + (x - 120 - cx - 140) * k, cy + (y - cy) * k; d.line([(cx + 140, cy), (ex, ey)], fill=col, width=8)
        if k >= 1: d.polygon([(ex, ey - 16), (ex + 28, ey), (ex, ey + 16)], fill=col); siluet(d, x, y, 180, col); d.text((x + 90, y), nm, font=font(HEAD, 40), fill=col, anchor="lm")
    if t > 3.6: kicker(d, "ТРИ АДРЕСАТА ОДНОГО СПИСКА УСЛОВИЙ", fill=INK)
    return im

def k_dva_siluet_stol(t, T):
    im, d = canvas("ЗА СТОЛОМ"); d.rounded_rectangle([W * 0.25, H * 0.62, W * 0.75, H * 0.70], radius=12, fill=(50, 52, 60))
    k1 = ease_out(seg(t, 0.2, 0.8)); k2 = ease_out(seg(t, 0.6, 1.2))
    siluet(d, W * 0.33, H * 0.46, 320, (60, 80, 130), k1); siluet(d, W * 0.67, H * 0.46, 320, (130, 50, 50), k2)
    podpis(d, W * 0.33, H * 0.80, "КИЕВ", "ТРИБУНАЛ · КОМПЕНСАЦИИ", BLUE); podpis(d, W * 0.67, H * 0.80, "МОСКВА", "ПОДПИСЬ · ПОЛНОМОЧИЯ", RED)
    k3 = ease_out_expo(seg(t, 1.6, 2.1))
    if k3 > 0: d.rectangle([W * 0.46, H * 0.56 - 40 * k3, W * 0.54, H * 0.62], fill=(226, 220, 200)); d.text((W * 0.5, H * 0.59 - 20 * k3), "?", font=font(HEAD, int(60 * k3) + 1), fill=RED, anchor="mm")
    for i, (txt, x, col, t0) in enumerate((("«ВЕЧНАЯ ЛОЖЬ»", W * 0.33, BLUE, 2.4), ("«ВЕЧНЫЙ МИР»", W * 0.67, RED, 3.0))):
        k = ease_out_expo(seg(t, t0, t0 + 0.4))
        if k > 0: plate(d, [x - 200 * k, H * 0.20, x + 200 * k, H * 0.28], (0, 0, 0, 190), 10); d.text((x, H * 0.24), txt, font=font(HEAD, int(44 * k) + 1), fill=col, anchor="mm")
    if t > 4.0: kicker(d, "ОДИН СТОЛ — ДВА РАЗНЫХ ПРЕДМЕТА", fill=INK)
    return im

def k_organigramma(t, T):
    im, d = canvas("ЦЕПОЧКА РЕШЕНИЯ"); lv = [[("ПРЕЗИДЕНТ США", W * 0.5)], [("ГОССЕКРЕТАРЬ", W * 0.30), ("СПЕЦПОСЛАННИК", W * 0.50), ("СОВЕТНИК", W * 0.70)], [("КИЕВ", W * 0.22), ("БРЮССЕЛЬ", W * 0.40), ("МОСКВА", W * 0.60), ("АНКАРА", W * 0.78)]]
    ys = (H * 0.28, H * 0.52, H * 0.76)
    for li, row in enumerate(lv):
        for nm, x in row:
            k = ease_out_expo(seg(t, 0.3 + li * 0.8, 0.7 + li * 0.8))
            if k <= 0: continue
            hot = (li == 1 and nm == "ГОССЕКРЕТАРЬ") or (li == 2 and nm == "МОСКВА") or li == 0; col = GOLD if hot and t > 3.2 else (60, 62, 70)
            d.rounded_rectangle([x - 150 * k, ys[li] - 40, x + 150 * k, ys[li] + 40], radius=10, fill=col); text_fit(d, (x, ys[li]), nm, HEAD, 32, 280, INK if col != GOLD else BG, anchor="mm")
            if li > 0:
                px = lv[0][0][1] if li == 1 else lv[1][0][1]; d.line([(px, ys[li - 1] + 40), (x, ys[li] - 40)], fill=(70, 72, 82), width=3)
    if t > 3.2:
        k = ease_io(seg(t, 3.2, 4.0)); pts = [(W * 0.5, ys[0] + 40), (W * 0.30, ys[1] - 40), (W * 0.30, ys[1] + 40), (W * 0.60, ys[2] - 40)]
        n = max(2, int(len(pts) * k)); d.line(pts[:n], fill=GOLD, width=8)
    if t > 4.4: kicker(d, "КТО ВЕДЁТ СЛЕДУЮЩИЙ ЭТАП — ВОПРОС ВНУТРИ АДМИНИСТРАЦИИ", fill=INK)
    return im

def k_rokirovka(t, T):
    im, d = canvas("КТО КОГО СМЕНИТ"); k = ease_io(seg(t, 1.2, 3.0)); xa, xb = W * 0.30, W * 0.70; y = H * 0.50
    x1 = xa + (xb - xa) * k; x2 = xb - (xb - xa) * k; y1 = y - 120 * math.sin(k * math.pi); y2 = y + 120 * math.sin(k * math.pi)
    siluet(d, x2, y2, 320, (60, 62, 70)); siluet(d, x1, y1, 320, GOLD)
    podpis(d, xa, H * 0.82, "УИТКОФФ · КУШНЕР" if k < 0.5 else "РУБИО", "ВЕЛИ ПЕРЕГОВОРЫ" if k < 0.5 else "СЛЕДУЮЩИЙ ЭТАП?", INK)
    podpis(d, xb, H * 0.82, "РУБИО" if k < 0.5 else "УИТКОФФ · КУШНЕР", "ОЦЕНИВАЕТ РЕЗУЛЬТАТ" if k < 0.5 else "ПРЕЖНЯЯ КОМАНДА", GREY)
    if t > 3.6: kicker(d, "ОДИН ФИКСИРУЕТ НЕУДАЧУ ДРУГИХ — И ПРЕТЕНДУЕТ НА ИХ МЕСТО", fill=INK)
    return im

def k_tribuna_pustoy_zal(t, T):
    im, d = canvas("КТО СЛУШАЕТ"); d.rectangle([W * 0.40, H * 0.44, W * 0.60, H * 0.62], fill=(50, 52, 60)); siluet(d, W * 0.5, H * 0.33, 260, (80, 82, 92))
    k = ease_io(seg(t, 1.0, 4.0)); gone = int(40 * k); idx = 0; rnd = random.Random(4); order = list(range(40)); rnd.shuffle(order); gone_set = set(order[:gone])
    for r in range(4):
        for c in range(10):
            x = W * 0.12 + c * (W * 0.76 / 9); y = H * 0.68 + r * 70; col = (36, 38, 44) if idx in gone_set else (90, 92, 102)
            d.rounded_rectangle([x - 26, y, x + 26, y + 44], radius=8, fill=col); idx += 1
    d.text((W - MX, H * 0.30), "%d ИЗ 40" % (40 - gone), font=font(HEAD, 90), fill=INK, anchor="rm"); d.text((W - MX, H * 0.40), "ОСТАЛИСЬ В ЗАЛЕ", font=font(HEAD, 32), fill=GREY, anchor="rm")
    if t > 4.2: kicker(d, "ЗАЯВЛЕНИЕ СДЕЛАНО. СЛУШАЮТ ЛИ ЕГО — ДРУГОЙ ВОПРОС", fill=INK)
    return im

def k_golos_iz_trubki(t, T):
    im, d = canvas("ПО ТЕЛЕФОНУ"); cx, cy = W * 0.22, H * 0.52
    d.rounded_rectangle([cx - 60, cy - 160, cx + 60, cy + 160], radius=40, fill=(70, 72, 82)); d.ellipse([cx - 90, cy - 220, cx + 90, cy - 100], fill=(70, 72, 82)); d.ellipse([cx - 90, cy + 100, cx + 90, cy + 220], fill=(70, 72, 82))
    for i in range(1, 5):
        a = int(255 * clamp(1.2 - i * 0.25) * (0.5 + 0.5 * math.sin(t * 6 + i))); l = rgba(); ImageDraw.Draw(l).arc([cx + 60 - i * 70, cy - i * 70, cx + 60 + i * 70, cy + i * 70], start=-40, end=40, fill=TEAL + (a,), width=10); im = over(im, l)
    d = ImageDraw.Draw(im); words = "РЮТТЕ ЗОВЁТ К УСТОЙЧИВОМУ МИРУ, ДАТЫ НЕ НАЗЫВАЕТ".split(); n = int(len(words) * ease_io(seg(t, 0.6, 3.4)))
    f = font(HEAD, 64); lines, cur = [], []
    for w in words[:n]:
        tr = " ".join(cur + [w])
        if d.textlength(tr, font=f) > W * 0.5: lines.append(" ".join(cur)); cur = [w]
        else: cur.append(w)
    if cur: lines.append(" ".join(cur))
    for i, l_ in enumerate(lines): d.text((W * 0.42, H * 0.36 + i * 84), l_, font=f, fill=INK)
    if n >= len(words): d.text((W * 0.42, H * 0.36 + len(lines) * 84 + 20), "ГЕНСЕК НАТО · ЗВОНОК В КИЕВ", font=font(HEAD, 34), fill=GREY)
    return im

def k_pustoy_stul(t, T):
    im, d = canvas("КТО НЕ ПРИШЁЛ"); d.ellipse([W * 0.20, H * 0.40, W * 0.80, H * 0.80], fill=(44, 46, 54))
    seats = [(W * 0.30, H * 0.36, "США", True), (W * 0.50, H * 0.30, "УКРАИНА", True), (W * 0.70, H * 0.36, "РОССИЯ", True), (W * 0.50, H * 0.86, "ЕВРОПА", False)]
    for i, (x, y, nm, here) in enumerate(seats):
        k = ease_out(seg(t, 0.3 + i * 0.4, 0.7 + i * 0.4))
        if k <= 0: continue
        if here: siluet(d, x, y, 180 * k, (90, 92, 102))
        else:
            d.rounded_rectangle([x - 50, y - 50, x + 50, y + 50], radius=10, outline=RED, width=6)
            if int(t * 2) % 2 == 0: d.text((x, y), "?", font=font(HEAD, 70), fill=RED, anchor="mm")
        d.text((x, y + 110 if here else y + 80), nm, font=font(HEAD, 34), fill=INK if here else RED, anchor="mm")
    if t > 3.4: text_fit(d, (W * 0.5, H * 0.60), "ЕВРОПЕЙЦЕВ ЗВАЛИ В МОСКВУ — НЕ ПРИЕХАЛИ", HEAD, 44, W * 0.5, GOLD, anchor="mm")
    return im

def k_beydzh(t, T):
    im, d = canvas("АККРЕДИТАЦИЯ"); k = ease_out(seg(t, 0.0, 0.8)); sw = 10 * math.sin(t * 2.2) * (1 - k * 0.5)
    bx, by, bw, bh = W * 0.5 - 320, H * 0.26 + (1 - k) * 200, 640, 620
    d.line([(W * 0.5 - 40, 0), (bx + bw / 2 + sw, by)], fill=(90, 92, 102), width=10); d.line([(W * 0.5 + 40, 0), (bx + bw / 2 + sw, by)], fill=(90, 92, 102), width=10)
    bx += sw; d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=24, fill=(236, 232, 222)); d.rectangle([bx, by, bx + bw, by + 90], fill=BLUE)
    d.text((bx + bw / 2, by + 45), "ПЕРЕГОВОРЫ · ПРЕССА", font=font(HEAD, 36), fill=INK, anchor="mm"); siluet(d, bx + bw / 2, by + 260, 240, (120, 122, 132))
    name = "МАРКО РУБИО"; role = "ГОССЕКРЕТАРЬ США"; n = int(len(name) * ease_io(seg(t, 1.0, 2.2))); n2 = int(len(role) * ease_io(seg(t, 2.2, 3.2)))
    d.text((bx + bw / 2, by + 440), name[:n], font=font(HEAD, 60), fill=(40, 38, 36), anchor="mm"); d.text((bx + bw / 2, by + 510), role[:n2], font=font(HEAD, 36), fill=(110, 106, 100), anchor="mm")
    for i in range(30): d.rectangle([bx + 60 + i * 17, by + 560, bx + 60 + i * 17 + (6 if i % 3 else 10), by + 600], fill=(40, 38, 36))
    return im

def k_kreslo_tablichka(t, T):
    im, d = canvas("КТО СЯДЕТ"); cx, cy = W * 0.5, H * 0.50
    d.rounded_rectangle([cx - 220, cy - 260, cx + 220, cy + 120], radius=40, fill=(70, 72, 82)); d.rounded_rectangle([cx - 260, cy + 60, cx + 260, cy + 180], radius=30, fill=(60, 62, 70)); d.rectangle([cx - 30, cy + 180, cx + 30, cy + 300], fill=(60, 62, 70))
    k = ease_out_expo(seg(t, 1.0, 1.5))
    if k > 0:
        d.rectangle([cx - 300 * k, H * 0.80, cx + 300 * k, H * 0.80 + 80], fill=(226, 220, 200)); d.text((cx, H * 0.80 + 40), "ГЛАВА ПЕРЕГОВОРНОЙ ГРУППЫ", font=font(HEAD, int(40 * k) + 1), fill=(40, 38, 36), anchor="mm")
    if t > 2.4 and int(t * 2) % 2 == 0: d.text((cx, cy - 80), "?", font=font(HEAD, 200), fill=RED, anchor="mm")
    if t > 3.4: kicker(d, "УИТКОФФ, КУШНЕР ИЛИ РУБИО — КРЕСЛО ПОКА ПУСТОЕ", fill=INK)
    return im

def k_gruppa_podsvetka(t, T):
    im, d = canvas("ОДИН ИЗ ПЯТИ"); names = ["УИТКОФФ", "КУШНЕР", "РУБИО", "ВЭНС", "ХЕГСЕТ"]; k = ease_io(seg(t, 1.4, 2.4))
    for i, nm in enumerate(names):
        x = W * (0.18 + i * 0.16); hot = i == 2; col = tuple(int(c) for c in (GOLD if hot else (90 - 50 * k, 92 - 50 * k, 102 - 50 * k)))
        siluet(d, x, H * 0.50, 320 if not hot else 320 + 40 * k, col); d.text((x, H * 0.78), nm, font=font(HEAD, 38), fill=GOLD if hot and k > 0.5 else (INK if k < 0.5 else GREY), anchor="mm")
    if k >= 1: d.text((W * 0.5, H * 0.88), "ЕДИНСТВЕННЫЙ, КТО НАЗВАЛ ПЕРЕГОВОРЫ ПРОВАЛОМ", font=font(HEAD, 40), fill=GOLD, anchor="mm")
    return im

KINDS = {"siluet_rol_svyazi": (k_siluet_rol_svyazi, 5.5), "dva_siluet_stol": (k_dva_siluet_stol, 6.0), "organigramma": (k_organigramma, 6.0), "rokirovka": (k_rokirovka, 5.5), "tribuna_pustoy_zal": (k_tribuna_pustoy_zal, 6.0),
         "golos_iz_trubki": (k_golos_iz_trubki, 5.5), "pustoy_stul": (k_pustoy_stul, 5.5), "beydzh": (k_beydzh, 5.5), "kreslo_tablichka": (k_kreslo_tablichka, 5.5), "gruppa_podsvetka": (k_gruppa_podsvetka, 5.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
