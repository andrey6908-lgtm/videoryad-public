#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья И — ЭФИРНАЯ ОБОЛОЧКА (10)."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, Okno, draw_country, title, kicker)
def canvas(ttl=""):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    if ttl: title(d, ttl)
    return im, d

def k_srochno_plashka(t, T):
    im, d = canvas(); k = ease_out_expo(seg(t, 0.2, 0.7)); ko = ease_io(seg(t, 4.4, 4.9)); y = MY + (1 - k) * -200 - ko * 300
    d.rectangle([MX, y, MX + 260, y + 90], fill=RED); d.text((MX + 130, y + 45), "СРОЧНО", font=font(HEAD, 48), fill=INK, anchor="mm")
    txt = "ПУТИН: ПОЛНОМОЧИЯ ЗЕЛЕНСКОГО ИСТЕКЛИ"; n = int(len(txt) * ease_io(seg(t, 0.6, 2.4))); f = font(HEAD, 48); plate(d, [MX + 260, y, W - MX, y + 90], (0, 0, 0, 220), 0); d.text((MX + 290, y + 45), txt[:n], font=f, fill=INK, anchor="lm")
    return im

def k_svodka_dnya(t, T):
    im, d = canvas("СВОДКА ДНЯ"); rows = [("ДРУЖКОВКА", "ПОД КОНТРОЛЕМ РФ", "▲", RED), ("КРАМАТОРСК", "4 КМ ДО ФРОНТА", "▲", GOLD), ("ЗАПОРОЖЬЕ", "ОДНА ДОРОГА", "▼", RED), ("ПЕРЕГОВОРЫ", "БЕЗ ДАТЫ", "—", GREY)]
    for i, (a, b, s, col) in enumerate(rows):
        k = ease_out_expo(seg(t, 0.4 + i * 0.6, 0.9 + i * 0.6))
        if k <= 0: continue
        y = H * 0.26 + i * 150; plate(d, [MX, y, MX + (W - 2 * MX) * k, y + 110], (28, 30, 36, 255), 10); d.rectangle([MX, y, MX + 16, y + 110], fill=col)
        d.text((MX + 50, y + 55), a, font=font(HEAD, 54), fill=INK, anchor="lm"); d.text((W * 0.48, y + 55), b, font=font(HEAD, 44), fill=GREY, anchor="lm")
        d.text((W - MX - 40, y + 55), s if s != "▲" and s != "▼" else ("^" if s == "▲" else "v"), font=font(HEAD, 60), fill=col, anchor="rm")
    return im

def k_chasy_mirovye(t, T):
    im, d = canvas("ПОКА В КИЕВЕ ПОЛДЕНЬ"); cities = (("ВАШИНГТОН", -7, GREY), ("КИЕВ", 0, GOLD), ("МОСКВА", 1, GREY))
    for i, (nm, off, col) in enumerate(cities):
        cx, cy, R = W * (0.22 + i * 0.28), H * 0.50, 170; d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col, width=8)
        for j in range(12): a = math.radians(j * 30); d.line([(cx + (R - 24) * math.cos(a), cy + (R - 24) * math.sin(a)), (cx + (R - 8) * math.cos(a), cy + (R - 8) * math.sin(a))], fill=col, width=4)
        hh = (12 + off + t * 0.25) % 12; mm = (t * 15) % 60; ah = math.radians(hh * 30 - 90); am = math.radians(mm * 6 - 90)
        d.line([(cx, cy), (cx + 90 * math.cos(ah), cy + 90 * math.sin(ah))], fill=INK, width=10); d.line([(cx, cy), (cx + 130 * math.cos(am), cy + 130 * math.sin(am))], fill=col, width=5)
        d.text((cx, cy + R + 50), nm, font=font(HEAD, 40), fill=col, anchor="mm"); d.text((cx, cy + R + 100), "%02d:%02d" % (int(hh) if hh else 12, int(mm)), font=font(HEAD, 36), fill=GREY, anchor="mm")
    return im

def k_pogoda_fronta(t, T):
    ok = Okno(34.0, 40.0, 46.5, 50.2); im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    for a in ("Ukraine", "Russia"): draw_country(lay, ok, a, (30, 32, 38, 255), (50, 52, 60, 255), 1)
    im = over(im, lay); d = ImageDraw.Draw(im); title(d, "ОБСТАНОВКА ПО УЧАСТКАМ")
    spots = [("КУПЯНСК", 37.6, 49.7, "ШТУРМЫ", RED), ("КРАМАТОРСК", 37.58, 48.72, "ДАВЛЕНИЕ", GOLD), ("ЗАПОРОЖЬЕ", 35.14, 47.84, "УДАРЫ", RED), ("ХЕРСОН", 32.6, 46.64, "ОБСТРЕЛЫ", GOLD)]
    for i, (nm, lo, la, st, col) in enumerate(spots):
        k = ease_out_expo(seg(t, 0.4 + i * 0.6, 0.9 + i * 0.6))
        if k <= 0: continue
        x, y = ok.xy(lo, la); x = clamp(x, MX + 120, W - MX - 120); y = clamp(y, MY + 110, H - MY - 70); plate(d, [x - 120 * k, y - 50, x + 120 * k, y + 50], (0, 0, 0, 200), 12); d.rectangle([x - 120 * k, y - 50, x - 120 * k + 12, y + 50], fill=col)
        if k > 0.8: d.text((x + 6, y - 20), nm, font=font(HEAD, 30), fill=INK, anchor="mm"); d.text((x + 6, y + 18), st, font=font(HEAD, 28), fill=col, anchor="mm")
    return im

def k_tablo_vyletov(t, T):
    im, d = canvas("ТАБЛО ПЕРЕГОВОРОВ"); rows = [("ВАШИНГТОН — МОСКВА", "ЗАДЕРЖАН", GOLD), ("КИЕВ — МОСКВА", "ОТМЕНЁН", RED), ("БРЮССЕЛЬ — МОСКВА", "НЕ ВЫЛЕТЕЛ", RED), ("АНКАРА — ВСЕ", "ПО РАСПИСАНИЮ", TEAL)]
    for i, (rt, st, col) in enumerate(rows):
        y = H * 0.26 + i * 150; d.rectangle([MX, y, W - MX, y + 110], fill=(24, 26, 31)); k = seg(t, 0.4 + i * 0.5, 0.9 + i * 0.5)
        d.text((MX + 40, y + 55), rt, font=font(HEAD, 50), fill=INK, anchor="lm")
        if k > 0:
            flip = (int(t * 10) % 2 == 0) and k < 1; txt = st if not flip else "".join(random.Random(int(t * 10) + i).choice("АБВГДЕЖЗ") for _ in st)
            d.rectangle([W * 0.60, y + 15, W - MX - 40, y + 95], fill=(36, 38, 44)); d.text((W * 0.62, y + 55), txt, font=font(HEAD, 48), fill=col if not flip else GREY, anchor="lm")
    return im

def k_bars_citat(t, T):
    im, d = canvas("КТО ЧТО СКАЗАЛ"); y = H * 0.50; plate(d, [MX, y - 80, W - MX, y + 80], (24, 26, 31, 255), 12)
    quotes = [("ПУТИН", "«ВЕЧНЫЙ МИР»", RED), ("СИБИГА", "«ВЕЧНАЯ ЛОЖЬ»", BLUE), ("РУБИО", "«УСТУПАТЬ НЕ ХОЧЕТ НИКТО»", GOLD), ("ФОН ДЕР ЛЯЙЕН", "«ЛЮБОЙ ЦЕНОЙ»", TEAL)]
    cyc = (t * 0.75) % len(quotes); i = int(cyc); p = cyc - i; who, q, col = quotes[i]; kx = ease_out_expo(clamp(p / 0.25)) * (1 - ease_io(clamp((p - 0.8) / 0.2)))
    x = MX + 40 + (1 - kx) * 400; f = font(HEAD, 70)
    d.text((x, y), q, font=f, fill=(INK[0], INK[1], INK[2]), anchor="lm")
    if int(t * 3) % 3 != 0: d.text((W - MX - 40, y), who, font=font(HEAD, 40), fill=col, anchor="rm")
    return im

def k_schetchik_prosmotrov(t, T):
    im, d = canvas("ЗАЯВЛЕНИЕ СИБИГИ · ПРОСМОТРЫ"); k = ease_out(seg(t, 0.3, 4.0)); v = int(2_400_000 * k)
    d.text((W / 2, H * 0.46), "{:,}".format(v).replace(",", " "), font=font(HEAD, 260), fill=INK, anchor="mm"); d.text((W / 2, H * 0.66), "ПРОСМОТРОВ ЗА СУТКИ · ЦИФРА УСЛОВНАЯ", font=font(HEAD, 40), fill=GREY, anchor="mm")
    d.rectangle([MX, H * 0.78, MX + (W - 2 * MX) * k, H * 0.78 + 10], fill=BLUE)
    return im

def k_dva_ekrana(t, T):
    im, d = canvas(); d.rectangle([0, 0, W / 2 - 4, H], fill=(60, 28, 28)); d.rectangle([W / 2 + 4, 0, W, H], fill=(28, 40, 70))
    L = ["ПОЛНОМОЧИЯ ИСТЕКЛИ", "СУДЬИ НЕЗАКОННЫ", "ЗОНА БЕЗОПАСНОСТИ"]; R = ["ТРИБУНАЛ 2027", "КОМПЕНСАЦИИ", "ВОЗВРАТ ТЕРРИТОРИЙ"]
    for i in range(3):
        kl = ease_out_expo(seg(t, 0.4 + i * 1.0, 0.8 + i * 1.0)); kr = ease_out_expo(seg(t, 0.9 + i * 1.0, 1.3 + i * 1.0)); y = H * 0.30 + i * 160
        if kl > 0: text_fit(d, (W * 0.25, y), L[i], HEAD, int(60 * kl) + 1, W * 0.44, INK, anchor="mm")
        if kr > 0: text_fit(d, (W * 0.75, y), R[i], HEAD, int(60 * kr) + 1, W * 0.44, INK, anchor="mm")
    d.text((W * 0.25, H * 0.12), "МОСКВА", font=font(HEAD, 48), fill=RED, anchor="mm"); d.text((W * 0.75, H * 0.12), "КИЕВ", font=font(HEAD, 48), fill=BLUE, anchor="mm")
    if t > 4.0: text_fit(d, (W / 2, H * 0.88), "НИ ОДНОГО ОБЩЕГО ПУНКТА", HEAD, 50, W - 2 * MX, GOLD, anchor="mm")
    return im

def k_infopanel_strany(t, T):
    im, d = canvas("УКРАИНА · КОРОТКО"); x0 = W * 0.18; k = ease_out_expo(seg(t, 0.2, 0.7)); d.rectangle([x0, H * 0.22, x0 + 300 * k, H * 0.30], fill=(0, 87, 183)); d.rectangle([x0, H * 0.30, x0 + 300 * k, H * 0.38], fill=(255, 215, 0))
    rows = [("НАСЕЛЕНИЕ", "~36 МЛН"), ("ПОД КОНТРОЛЕМ РФ", "~19 %"), ("ГРАНИЦА С ЕС", "1 200 КМ")]
    for i, (a, b) in enumerate(rows):
        kk = ease_out_expo(seg(t, 1.0 + i * 0.7, 1.5 + i * 0.7))
        if kk <= 0: continue
        y = H * 0.46 + i * 130; d.text((x0, y), a, font=font(HEAD, 36), fill=GREY); d.text((x0, y + 40), b, font=font(HEAD, int(70 * kk) + 1), fill=INK)
    if t > 3.6: kicker(d, "ЦИФРЫ УСЛОВНЫЕ — ПРОТОТИП ПАНЕЛИ", fill=GREY)
    return im

def k_timer_efira(t, T):
    im, d = canvas("С МОМЕНТА ЗАЯВЛЕНИЯ"); secs = int(3600 * 14 + t * 60); hh, mm, ss = secs // 3600, (secs % 3600) // 60, secs % 60
    d.text((W / 2, H * 0.46), "%02d:%02d:%02d" % (hh, mm, ss), font=font(HEAD, 300), fill=INK, anchor="mm"); d.text((W / 2, H * 0.66), "БЕЗ ОТВЕТА ИЗ МОСКВЫ", font=font(HEAD, 60), fill=RED, anchor="mm")
    if int(t * 2) % 2 == 0: d.ellipse([W / 2 - 440, H * 0.44 - 14, W / 2 - 412, H * 0.44 + 14], fill=RED)
    return im

KINDS = {"srochno_plashka": (k_srochno_plashka, 5.5), "svodka_dnya": (k_svodka_dnya, 5.5), "chasy_mirovye": (k_chasy_mirovye, 5.5), "pogoda_fronta": (k_pogoda_fronta, 5.5), "tablo_vyletov": (k_tablo_vyletov, 5.5),
         "bars_citat": (k_bars_citat, 6.0), "schetchik_prosmotrov": (k_schetchik_prosmotrov, 5.0), "dva_ekrana": (k_dva_ekrana, 5.5), "infopanel_strany": (k_infopanel_strany, 5.5), "timer_efira": (k_timer_efira, 5.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
