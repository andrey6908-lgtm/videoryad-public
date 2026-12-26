#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья К — СЛОВО И ТЕКСТ (10): приёмы канала «Перевод с дипломатического»."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, BODY, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, title, kicker)
def canvas(ttl=""):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    if ttl: title(d, ttl)
    return im, d

def k_marker_slovo(t, T):
    im, d = canvas("ЧТО ИМЕННО СКАЗАНО"); words = "РОССИЯ ДОБИВАЕТСЯ МИРА С УКРАИНОЙ НАВСЕГДА".split(); size = 96; f = font(HEAD, size)
    while size > 30 and sum(d.textlength(w, font=f) for w in words) + 40 * (len(words) - 1) > W - 2 * MX: size -= 4; f = font(HEAD, size)
    x = MX; y = H * 0.46; boxes = []
    for w in words:
        tw = d.textlength(w, font=f); boxes.append((x, tw)); x += tw + 40
    k = ease_io(seg(t, 1.2, 2.2)); bx, bw = boxes[-1]
    if k > 0:
        l = rgba(); dl = ImageDraw.Draw(l)
        for j in range(3): dl.line([(bx - 14, y + 20 + j * 30), (bx - 14 + (bw + 28) * k, y + 24 + j * 30)], fill=GOLD + (150,), width=34)
        im = over(im, l); d = ImageDraw.Draw(im)
    x = MX
    for w, (bx_, tw) in zip(words, boxes): d.text((bx_, y), w, font=f, fill=INK)
    if t > 2.6: text_fit(d, (MX, H * 0.68), "«НАВСЕГДА» — ПОКА НЕ СМЕНИТСЯ ВЛАСТЬ В КИЕВЕ", HEAD, 50, W - 2 * MX, GOLD)
    return im

def k_zacherknuto_zameneno(t, T):
    im, d = canvas("ПЕРЕВОД"); f = font(HEAD, 120); w = "УСТОЙЧИВЫЙ МИР"; tw = d.textlength(w, font=f); x = W / 2 - tw / 2; y = H * 0.50
    d.text((x, y), w, font=f, fill=GREY, anchor="lm"); k = ease_io(seg(t, 1.0, 1.8))
    if k > 0: d.line([(x - 10, y + 6), (x - 10 + (tw + 20) * k, y - 6)], fill=RED, width=14)
    k2 = ease_io(seg(t, 2.0, 3.6)); w2 = "МИР БЕЗ ДАТЫ И УСЛОВИЙ"; n = int(len(w2) * k2)
    if n: text_fit(d, (W / 2, H * 0.30), w2[:n], HEAD, 96, W - 2 * MX, TEAL, anchor="mm")
    if t > 4.0: kicker(d, "РЮТТЕ · ЗВОНОК В КИЕВ", fill=GREY)
    return im

def k_slovar_karta(t, T):
    im, d = canvas(); k = ease_out(seg(t, 0.0, 0.6)); plate(d, [MX + 100, H * 0.16 + (1 - k) * 60, W - MX - 100, H * 0.84 + (1 - k) * 60], (24, 26, 31, 255), 20)
    x0, y0 = MX + 160, H * 0.16 + (1 - k) * 60 + 60; d.text((x0, y0), "ВЕ́ЧНЫЙ МИР", font=font(HEAD, 110), fill=INK); d.text((x0, y0 + 130), "сущ., дипл. · произносится в Кремле", font=font(BODY, 34), fill=GREY)
    for i, (lab, val, col) in enumerate((("ПО-ДИПЛОМАТИЧЕСКИ", "соглашение, которое не отменит следующая власть", GREY), ("ПО-ЧЕЛОВЕЧЕСКИ", "сначала решим, чья подпись законна", TEAL))):
        kk = ease_io(seg(t, 1.2 + i * 1.2, 2.2 + i * 1.2))
        if kk <= 0: continue
        y = y0 + 220 + i * 190; d.text((x0, y), "%d. %s" % (i + 1, lab), font=font(HEAD, 36), fill=col); d.text((x0, y + 50), val[:int(len(val) * kk)], font=font(BODY, 44), fill=INK)
    return im

def k_chat_perevod(t, T):
    im, d = canvas("ЧАТ-ПЕРЕВОД"); msgs = [("L", "Мы добиваемся вечного мира с Украиной.", GREY, 0.2), ("R", "Перевод: сначала вопрос, кто имеет право подписывать.", TEAL, 1.6), ("L", "Полномочия президента Украины истекли.", GREY, 3.0), ("R", "Перевод: подпись Зеленского можно будет оспорить.", TEAL, 4.2)]
    f = font(BODY, 40); y = H * 0.22
    for side, txt, col, t0 in msgs:
        k = ease_out_expo(seg(t, t0, t0 + 0.4))
        if k <= 0: break
        typing = t < t0 + 0.9; tw = min(d.textlength(txt, font=f) + 60, W * 0.6); x0 = MX if side == "L" else W - MX - tw
        plate(d, [x0, y, x0 + tw, y + 90], (36, 38, 44, 255) if side == "L" else (20, 70, 70, 255), 24)
        if typing: 
            for j in range(3): d.ellipse([x0 + 40 + j * 30, y + 40 - 6 + 6 * math.sin(t * 8 + j), x0 + 56 + j * 30, y + 56 - 6 + 6 * math.sin(t * 8 + j)], fill=INK)
        else: d.text((x0 + 30, y + 45), txt, font=f, fill=INK, anchor="lm")
        y += 130
    return im

def k_slovo_vzryv(t, T):
    im, d = canvas(); a, b = "НАВСЕГДА", "НЕНАДОЛГО"; k = seg(t, 1.2, 2.4); k2 = seg(t, 2.4, 3.6); f = font(HEAD, 220); rnd = random.Random(1)
    if k2 <= 0:
        tw = sum(d.textlength(ch, font=f) for ch in a); x = W / 2 - tw / 2
        for i, ch in enumerate(a):
            dx, dy = rnd.uniform(-600, 600) * ease_io(k), rnd.uniform(-300, 300) * ease_io(k); d.text((clamp(x + dx, MX, W - MX - 160), clamp(H / 2 + dy, MY + 120, H - MY - 120)), ch, font=f, fill=INK, anchor="lm"); x += d.textlength(ch, font=f)
    else:
        tw = sum(d.textlength(ch, font=f) for ch in b); x = W / 2 - tw / 2
        for i, ch in enumerate(b):
            dx, dy = rnd.uniform(-600, 600) * (1 - ease_io(k2)), rnd.uniform(-300, 300) * (1 - ease_io(k2)); d.text((clamp(x + dx, MX, W - MX - 160), clamp(H / 2 + dy, MY + 120, H - MY - 120)), ch, font=f, fill=RED, anchor="lm"); x += d.textlength(ch, font=f)
    if t > 3.8: d.text((W / 2, H * 0.84), "ЧТО ОСТАНЕТСЯ ОТ СЛОВА ПРИ СЛЕДУЮЩЕЙ ВЛАСТИ", font=font(HEAD, 40), fill=GREY, anchor="mm")
    return im

def k_podcherk_begushchiy(t, T):
    im, d = canvas("ПОД ГОЛОС"); lines = ["ВОЕННЫМ ПУТЁМ КОНФЛИКТ НЕ ЗАВЕРШИТЬ.", "ПРЕЖНИЕ УСИЛИЯ РЕЗУЛЬТАТА НЕ ДАЛИ.", "ЗНАЧИТ, ТОТ ЖЕ ПУТЬ, НО ЗАНОВО."]; f = font(HEAD, 70); tot = sum(d.textlength(l, font=f) for l in lines); run = tot * ease_io(seg(t, 0.4, T - 0.6)); acc = 0
    for i, l in enumerate(lines):
        y = H * 0.32 + i * 130; d.text((MX, y), l, font=f, fill=INK); tw = d.textlength(l, font=f); part = clamp((run - acc) / tw); acc += tw
        if part > 0: d.line([(MX, y + 84), (MX + tw * part, y + 84)], fill=RED if i == 2 else GOLD, width=10)
    return im

def k_kavychki_krupno(t, T):
    im, d = canvas(); k = ease_out_expo(seg(t, 0.2, 0.7)); fq = font(HEAD, int(520 * k) + 1); d.text((MX + 40, H * 0.10), "«", font=fq, fill=(50, 52, 60)); d.text((W - MX - 40, H * 0.30), "»", font=fq, fill=(50, 52, 60), anchor="ra")
    txt = "ЭТО НЕ ВЕЧНЫЙ МИР, А ВЕЧНАЯ РОССИЙСКАЯ ЛОЖЬ"; n = int(len(txt) * ease_io(seg(t, 0.8, 3.2)))
    text_fit(d, (W / 2, H * 0.46), txt[:n], HEAD, 90, W - 2 * MX - 200, INK, anchor="mm")
    if n >= len(txt): d.text((W / 2, H * 0.80), "АНДРЕЙ СИБИГА · МИД УКРАИНЫ", font=font(HEAD, 40), fill=GREY, anchor="mm")
    return im

def k_schetchik_slov(t, T):
    im, d = canvas("СКОЛЬКО РАЗ ПРОЗВУЧАЛО"); k = ease_out(seg(t, 0.3, 3.8)); n = int(27 * k)
    d.text((W * 0.30, H * 0.52), "%d" % n, font=font(HEAD, 400), fill=INK, anchor="mm"); d.text((W * 0.66, H * 0.42), "«МИР»", font=font(HEAD, 140), fill=GOLD); d.text((W * 0.66, H * 0.60), "ЗА 40 МИНУТ ИНТЕРВЬЮ", font=font(HEAD, 44), fill=GREY)
    d.text((W * 0.66, H * 0.70), "«ПОДПИСЬ» — 0 РАЗ · УСЛОВНО", font=font(HEAD, 44), fill=RED)
    return im

def k_kontrast_shrift(t, T):
    im, d = canvas(); k = ease_out(seg(t, 0.2, 0.8)); text_fit(d, (W / 2, H * 0.32), "«Стороны продолжат консультации в конструктивном ключе»", "PTSerif-Italic.ttf", int(54 * k) + 1, W - 2 * MX, GREY, anchor="mm")
    d.line([(W * 0.4, H * 0.44), (W * 0.6, H * 0.44)], fill=TEAL, width=6); k2 = ease_out_expo(seg(t, 1.4, 1.9))
    if k2 > 0: text_fit(d, (W / 2, H * 0.60), "НИ О ЧЁМ НЕ ДОГОВОРИЛИСЬ", HEAD, int(150 * k2) + 1, W - 2 * MX, INK, anchor="mm")
    if t > 2.8: d.text((W / 2, H * 0.84), "ПЕРЕВОД С ДИПЛОМАТИЧЕСКОГО", font=font(HEAD, 40), fill=TEAL, anchor="mm")
    return im

def k_lupa_po_tekstu(t, T):
    im, d = canvas("МЕЛКИМ ШРИФТОМ"); lines = ["Стороны подтверждают приверженность Уставу ООН.", "Условия прекращения огня подлежат согласованию.", "Полномочия подписантов проверяются судом.", "Срок действия соглашения — бессрочно.", "Пересмотр возможен по решению сторон."]
    f = font(BODY, 34)
    for i, l in enumerate(lines): d.text((MX + 60, H * 0.26 + i * 70), l, font=f, fill=GREY)
    k = ease_io(seg(t, 0.6, 3.2)); li = 2; y = H * 0.26 + li * 70 + 17; x = MX + 60 + (W * 0.55) * k; R = 150
    src = im.crop((int(x - R / 2), int(y - R / 2), int(x + R / 2), int(y + R / 2))).resize((2 * R, 2 * R)); mask = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(mask).ellipse([0, 0, 2 * R, 2 * R], fill=255)
    im.paste(src, (int(x - R), int(y - R)), mask); d = ImageDraw.Draw(im); d.ellipse([x - R, y - R, x + R, y + R], outline=GOLD, width=10); d.line([(x + R * 0.7, y + R * 0.7), (x + R * 1.4, y + R * 1.4)], fill=GOLD, width=18)
    if t > 3.4: kicker(d, "«ПРОВЕРЯЮТСЯ СУДОМ» — ТЕМ САМЫМ, ЧЬИ СУДЬИ ПОД ВОПРОСОМ", fill=GOLD)
    return im

KINDS = {"marker_slovo": (k_marker_slovo, 5.0), "zacherknuto_zameneno": (k_zacherknuto_zameneno, 5.5), "slovar_karta": (k_slovar_karta, 5.5), "chat_perevod": (k_chat_perevod, 6.0), "slovo_vzryv": (k_slovo_vzryv, 5.5),
         "podcherk_begushchiy": (k_podcherk_begushchiy, 6.0), "kavychki_krupno": (k_kavychki_krupno, 5.0), "schetchik_slov": (k_schetchik_slov, 5.0), "kontrast_shrift": (k_kontrast_shrift, 5.0), "lupa_po_tekstu": (k_lupa_po_tekstu, 5.0)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
