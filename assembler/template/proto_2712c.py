#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья В — ДОКУМЕНТЫ И ПУБЛИКАЦИИ (10)."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, BODY, BODYB, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, title, kicker)
PAPER = (232, 228, 216); INKD = (40, 38, 36)

def canvas(ttl=""):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    if ttl: title(d, ttl)
    return im, d
def sheet(d, x, y, w, h, k=1.0): d.rectangle([x + 12, y + 12 + (1 - k) * 40, x + w + 12, y + h + 12 + (1 - k) * 40], fill=(0, 0, 0)); d.rectangle([x, y + (1 - k) * 40, x + w, y + h + (1 - k) * 40], fill=PAPER)

def k_punkt_dogovora(t, T):
    im, d = canvas("ПУНКТ, О КОТОРЫЙ СПОТКНУТСЯ"); k = ease_out(seg(t, 0.0, 0.6)); px, py, pw, ph = W * 0.30, H * 0.14, 780, 820
    sheet(d, px, py, pw, ph, k); d.text((px + pw / 2, py + 60), "СОГЛАШЕНИЕ", font=font(HEAD, 40), fill=INKD, anchor="mm")
    rnd = random.Random(5)
    for i in range(16):
        y = py + 120 + i * 40; w = rnd.uniform(0.6, 0.92) * (pw - 100); d.rectangle([px + 50, y, px + 50 + w, y + 10], fill=(160, 156, 148))
    k2 = ease_io(seg(t, 1.2, 2.2)); y = py + 120 + 7 * 40
    if k2 > 0:
        l = rgba(); ImageDraw.Draw(l).rectangle([px + 44, y - 12, px + 44 + (pw - 88) * k2, y + 62], fill=GOLD + (120,)); im = over(im, l); d = ImageDraw.Draw(im)
    k3 = ease_out_expo(seg(t, 2.4, 2.9))
    if k3 > 0:
        bx, by, bw = MX, H * 0.36, W * 0.26 - 20
        plate(d, [bx, by, bx + bw + 20 * k3, by + 260], (0, 0, 0, 200), 12); f = font(HEAD, 40)
        for i, l_ in enumerate(("П. 7. ПОЛНОМОЧИЯ", "СТОРОН ПОДТВЕРЖДАЮТСЯ", "КОНСТИТУЦИОННЫМ", "СУДОМ УКРАИНЫ")):
            d.text((bx + 20, by + 20 + i * 56), l_, font=f, fill=GOLD if i == 0 else INK)
    if t > 3.6: kicker(d, "ИМЕННО ЭТОТ ПУНКТ СЛЕДУЮЩАЯ ВЛАСТЬ ОСПОРИТ ПЕРВЫМ", fill=INK)
    return im

def k_mashinka(t, T):
    im, d = canvas("ЗАЯВЛЕНИЕ"); sheet(d, W * 0.12, H * 0.20, W * 0.76, H * 0.62)
    lines = ["УСТУПАТЬ НЕ ХОЧЕТ НИ ОДНА СТОРОНА.", "ОСОБЕННО РОССИЯ.", "", "— МАРКО РУБИО, ГОССЕКРЕТАРЬ США"]
    total = sum(len(l) + 1 for l in lines); n = int(total * ease_io(seg(t, 0.4, 4.4))); f = font(HEAD, 56); y = H * 0.27; left = n
    for i, l in enumerate(lines):
        take = l[:max(0, min(len(l), left))]; left -= len(l) + 1
        if take: d.text((W * 0.16, y), take, font=f, fill=INKD if i < 3 else RED)
        if 0 <= left + len(l) + 1 - len(take) and len(take) < len(l) and left + len(l) + 1 > 0:
            cx = W * 0.16 + d.textlength(take, font=f); d.rectangle([cx + 4, y + 6, cx + 30, y + 60], fill=(80, 78, 76)); break
        y += 90
    jolt = 3 if (int(t * 12) % 2 == 0 and n < total) else 0
    d.rectangle([W * 0.12, H * 0.82 - 10 + jolt, W * 0.88, H * 0.82 + jolt], fill=(60, 58, 56))
    return im

def k_gazeta_shapka(t, T):
    im, d = canvas(); k = ease_out_expo(seg(t, 0.2, 0.8)); y0 = H * 0.16 + (1 - k) * 200
    d.rectangle([MX, y0, W - MX, y0 + H * 0.66], fill=PAPER); d.rectangle([MX, y0, W - MX, y0 + 12], fill=INKD); d.rectangle([MX, y0 + 150, W - MX, y0 + 156], fill=INKD)
    d.text((MX + 40, y0 + 40), "THE JERUSALEM POST", font=font(HEAD, 84), fill=INKD); d.text((W - MX - 40, y0 + 80), "25 ДЕКАБРЯ 2026", font=font(HEAD, 36), fill=(110, 106, 100), anchor="rm")
    k2 = ease_io(seg(t, 1.0, 2.6)); head = "ЕВРЕЙСКАЯ ОБЩИНА ЗАПОРОЖЬЯ ГОТОВИТ СРОЧНУЮ ЭВАКУАЦИЮ"; n = int(len(head) * k2)
    f = font(HEAD, 74); words = head[:n]; lines = []; cur = ""
    for w in words.split(" "):
        tr = (cur + " " + w).strip()
        if d.textlength(tr, font=f) > W - 2 * MX - 80 and cur: lines.append(cur); cur = w
        else: cur = tr
    if cur: lines.append(cur)
    for i, l in enumerate(lines[:3]): d.text((MX + 40, y0 + 200 + i * 90), l, font=f, fill=INKD)
    rnd = random.Random(9)
    for i in range(6):
        y = y0 + 500 + i * 28
        if t > 3.0: d.rectangle([MX + 40, y, MX + 40 + rnd.uniform(0.4, 0.9) * (W - 2 * MX - 80), y + 8], fill=(150, 146, 138))
    title(d, "ЧТО ПИШЕТ ПРЕССА")
    return im

def k_nota_podpis(t, T):
    im, d = canvas("НОТА"); sheet(d, W * 0.28, H * 0.14, 840, 820); x0, y0 = W * 0.28, H * 0.14
    d.rectangle([x0, y0, x0 + 840, y0 + 90], fill=(60, 80, 130)); d.text((x0 + 420, y0 + 45), "МИНИСТЕРСТВО ИНОСТРАННЫХ ДЕЛ", font=font(HEAD, 32), fill=INK, anchor="mm")
    rnd = random.Random(2)
    for i in range(12):
        vis = seg(t, 0.4 + i * 0.15, 0.6 + i * 0.15); y = y0 + 140 + i * 40
        if vis > 0: d.rectangle([x0 + 60, y, x0 + 60 + rnd.uniform(0.5, 0.9) * 720 * vis, y + 10], fill=(150, 146, 138))
    k = ease_io(seg(t, 2.6, 3.8))
    if k > 0:
        pts = []; sx, sy = x0 + 480, y0 + 700
        for i in range(int(60 * k) + 1):
            u = i / 60; pts.append((sx + u * 260, sy + 30 * math.sin(u * 14) * (1 - u * 0.5) - u * 20))
        if len(pts) > 1: d.line(pts, fill=(20, 30, 90), width=5, joint="curve")
    d.text((x0 + 60, y0 + 700), "ПОДПИСЬ:", font=font(HEAD, 30), fill=INKD)
    if t > 4.0: kicker(d, "ПОДПИСЬ ЕСТЬ. ВОПРОС — ЧЬЯ И НАДОЛГО ЛИ", fill=INK)
    return im

def k_shtamp_sekretno(t, T):
    im, d = canvas("ЧТО В ПАПКЕ"); k = ease_out(seg(t, 0.0, 0.6)); x0, y0 = W * 0.26, H * 0.16 + (1 - k) * 80
    d.rounded_rectangle([x0, y0 + 40, x0 + 900, y0 + 760], radius=16, fill=(170, 140, 90)); d.rounded_rectangle([x0, y0, x0 + 300, y0 + 60], radius=12, fill=(170, 140, 90))
    d.text((x0 + 40, y0 + 90), "ПЕРЕГОВОРЫ · УСЛОВИЯ СТОРОН", font=font(HEAD, 40), fill=INKD)
    for i in range(5): d.rectangle([x0 + 40, y0 + 170 + i * 60, x0 + 700, y0 + 182 + i * 60], fill=(120, 96, 60))
    ks = ease_out_expo(seg(t, 1.8, 2.1))
    if ks > 0:
        sc = 1.8 - 0.8 * ks; st = Image.new("RGBA", (800, 220), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([8, 8, 792, 212], radius=16, outline=RED + (255,), width=12); sd.text((400, 110), "НЕ ОГЛАШАЕТСЯ", font=font(HEAD, 100), fill=RED + (255,), anchor="mm")
        st = st.rotate(-14, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * sc), int(st.height * sc)))
        l = rgba(); l.alpha_composite(st, (int(x0 + 450 - st.width / 2), int(y0 + 450 - st.height / 2))); im = over(im, l); d = ImageDraw.Draw(im)
    if t > 3.2: kicker(d, "РУБИО ГОВОРИТ ОБ УСТУПКАХ, НО СПИСОК НЕ ПОКАЗЫВАЕТ", fill=INK)
    return im

def k_messendzher_post(t, T):
    im, d = canvas("ЧТО ПИШУТ КАНАЛЫ"); k = ease_out(seg(t, 0.0, 0.5)); cw, ch = 1100, 640; cx, cy = W / 2, H / 2 + 30; s = 0.94 + 0.06 * k
    box = [cx - cw * s / 2, cy - ch * s / 2, cx + cw * s / 2, cy + ch * s / 2]; plate(d, box, (28, 34, 44, 255), 24)
    x0, y0 = box[0] + 40, box[1] + 36; d.ellipse([x0, y0, x0 + 72, y0 + 72], fill=(50, 120, 190)); d.text((x0 + 36, y0 + 36), "ЗП", font=font(HEAD, 32), fill=INK, anchor="mm")
    d.text((x0 + 92, y0 + 4), "Запорожье · Общины", font=font(BODYB, 32), fill=INK); d.text((x0 + 92, y0 + 42), "канал", font=font(BODY, 24), fill=GREY)
    text = "Организаторы просят автобусы, водителей и топливо. Число обращений растёт с каждым часом. Выезд с левого берега — по единственной объездной дороге."
    f = font(BODY, 32); words = text.split(); lines = []; cur = ""
    for w in words:
        tr = (cur + " " + w).strip()
        if d.textlength(tr, font=f) > cw - 100 and cur: lines.append(cur); cur = w
        else: cur = tr
    if cur: lines.append(cur)
    tot = sum(len(l) + 1 for l in lines); n = int(tot * ease_io(seg(t, 0.4, 3.2))); y = y0 + 110; left = n
    for l in lines:
        take = l[:max(0, min(len(l), left))]; left -= len(l) + 1
        if take: d.text((x0, y), take, font=f, fill=INK)
        y += 44
    views = int(6393 * ease_out(seg(t, 0.4, 4.0))); d.text((box[2] - 40, box[3] - 40), "%s просмотров · 13:02" % format(views, ",").replace(",", " "), font=font(BODY, 26), fill=GREY, anchor="rm")
    return im

def k_obeshchali_sdelali(t, T):
    im, d = canvas("ОБЕЩАЛИ — СДЕЛАЛИ"); rows = [("ТРИБУНАЛ ЗАРАБОТАЕТ", False), ("КОМПЕНСАЦИИ НАЧНУТСЯ", False), ("«ВИВАЛЬДИ» ЗАВЕРШЕНА", False), ("МОСТЫ ВОССТАНОВЛЕНЫ", False), ("АВТОБУСЫ НАЙДЕНЫ", True)]
    for i, (txt, ok) in enumerate(rows):
        y = H * 0.24 + i * 120; k = ease_out_expo(seg(t, 0.4 + i * 0.6, 0.8 + i * 0.6))
        d.text((MX + 140, y), txt, font=font(HEAD, 56), fill=INK)
        if k <= 0: continue
        cx, cy = MX + 60, y + 30; s = 28 * k
        if ok: d.line([(cx - s, cy), (cx - s / 3, cy + s * 0.8), (cx + s, cy - s * 0.7)], fill=TEAL, width=12, joint="curve")
        else: d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=RED, width=12); d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=RED, width=12)
    if t > 4.2: kicker(d, "ЧЕТЫРЕ ОБЕЩАНИЯ ИЗ ПЯТИ — В ПРОЦЕССЕ. СТАТУСЫ УСЛОВНЫЕ", fill=GREY)
    return im

def k_protokol_golosovaniya(t, T):
    im, d = canvas("КТО КАК ГОЛОСОВАЛ"); rows = [("ПОЛЬША", 0), ("ГЕРМАНИЯ", 0), ("ФРАНЦИЯ", 0), ("ВЕНГРИЯ", 1), ("СЛОВАКИЯ", 2), ("ИТАЛИЯ", 0), ("ЧЕХИЯ", 0)]
    cols = [("ЗА", TEAL), ("ПРОТИВ", RED), ("ВОЗДЕРЖ.", GREY)]; x0 = MX; cw = 260
    for j, (c, col) in enumerate(cols): d.text((W * 0.5 + j * cw, H * 0.20), c, font=font(HEAD, 34), fill=col, anchor="mm")
    for i, (nm, v) in enumerate(rows):
        y = H * 0.27 + i * 82; d.text((x0, y), nm, font=font(HEAD, 40), fill=INK); k = ease_out_expo(seg(t, 0.4 + i * 0.45, 0.7 + i * 0.45))
        d.line([(x0, y + 60), (W - MX, y + 60)], fill=(40, 42, 48), width=2)
        if k > 0: cx = W * 0.5 + v * cw; d.rounded_rectangle([cx - 90 * k, y + 6, cx + 90 * k, y + 50], radius=10, fill=cols[v][1])
    if t > 4.2: kicker(d, "ТАБЛИЦА УСЛОВНАЯ — ПРОТОТИП", fill=GREY)
    return im

def k_kalendar_dedlayn(t, T):
    im, d = canvas("ДО КАКОГО ЧИСЛА"); x0, y0, cw, chh = W * 0.30, H * 0.20, 110, 100
    d.rectangle([x0 - 20, y0 - 90, x0 + 7 * cw + 20, y0 + 5 * chh + 20], fill=PAPER); d.rectangle([x0 - 20, y0 - 90, x0 + 7 * cw + 20, y0 - 20], fill=RED)
    d.text((x0 + 3.5 * cw, y0 - 55), "ЯНВАРЬ 2027", font=font(HEAD, 44), fill=INK, anchor="mm")
    day_t = 0
    for dday in range(1, 32):
        c, r = (dday + 3) % 7, (dday + 3) // 7; x, y = x0 + c * cw, y0 + r * chh
        d.text((x + cw / 2, y + chh / 2), str(dday), font=font(HEAD, 40), fill=INKD, anchor="mm")
        if dday < 15:
            k = seg(t, 0.4 + dday * 0.14, 0.5 + dday * 0.14)
            if k > 0: d.line([(x + 20, y + 20), (x + 20 + (cw - 40) * k, y + chh - 20)], fill=RED, width=6)
        if dday == 15 and t > 2.8:
            kk = ease_out_expo(seg(t, 2.8, 3.2)); d.ellipse([x + 10 - 10 * (1 - kk), y + 5 - 10 * (1 - kk), x + cw - 10 + 10 * (1 - kk), y + chh - 5 + 10 * (1 - kk)], outline=RED, width=8)
    d.text((W * 0.80, H * 0.45), "15 ЯНВАРЯ", font=font(HEAD, 64), fill=RED, anchor="mm"); d.text((W * 0.80, H * 0.53), "СРОК УСЛОВНЫЙ", font=font(HEAD, 32), fill=GREY, anchor="mm")
    return im

def k_citata_na_blanke(t, T):
    im, d = canvas("НА БЛАНКЕ"); sheet(d, W * 0.18, H * 0.16, W * 0.64, H * 0.70); x0, y0 = W * 0.18, H * 0.16
    d.rectangle([x0, y0, x0 + 30, y0 + H * 0.70], fill=(60, 80, 130)); d.text((x0 + 70, y0 + 40), "ГОССЕКРЕТАРЬ · ВАШИНГТОН", font=font(HEAD, 30), fill=(110, 106, 100))
    text = "ВОЕННЫМ ПУТЁМ ЭТОТ КОНФЛИКТ НЕ ЗАВЕРШИТЬ. ЗНАЧИТ, ЗАКАНЧИВАТЬ ЕГО ПРИДЁТСЯ ПЕРЕГОВОРАМИ."
    f = font(HEAD, 62); words = text.split(); lines = []; cur = ""
    for w in words:
        tr = (cur + " " + w).strip()
        if d.textlength(tr, font=f) > W * 0.64 - 160 and cur: lines.append(cur); cur = w
        else: cur = tr
    if cur: lines.append(cur)
    tot = sum(len(l) + 1 for l in lines); n = int(tot * ease_io(seg(t, 0.4, 3.6))); y = y0 + 120; left = n
    for l in lines:
        take = l[:max(0, min(len(l), left))]; left -= len(l) + 1
        if take: d.text((x0 + 70, y), take, font=f, fill=INKD)
        y += 84
    if n >= tot: d.text((x0 + 70, y0 + H * 0.70 - 80), "МАРКО РУБИО", font=font(HEAD, 40), fill=RED)
    return im

KINDS = {"punkt_dogovora": (k_punkt_dogovora, 6.0), "mashinka": (k_mashinka, 6.0), "gazeta_shapka": (k_gazeta_shapka, 5.5), "nota_podpis": (k_nota_podpis, 6.0), "shtamp_sekretno": (k_shtamp_sekretno, 5.5),
         "messendzher_post": (k_messendzher_post, 5.5), "obeshchali_sdelali": (k_obeshchali_sdelali, 6.0), "protokol_golosovaniya": (k_protokol_golosovaniya, 6.0), "kalendar_dedlayn": (k_kalendar_dedlayn, 5.5), "citata_na_blanke": (k_citata_na_blanke, 5.5)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
