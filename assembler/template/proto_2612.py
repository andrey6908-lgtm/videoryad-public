#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ПРОТОТИПЫ НОВЫХ ЭФФЕКТОВ 26.12.2026 (его слово: «сделай мне их визуально… как они крутятся в динамике, утвердим»).
Чистый PIL (без numpy), кадры уходят в ffmpeg трубой. Считается в облаке прогоном fx-proba (модуль подменяет fx_trans6.py):
    python3 proto_2612.py A.jpg B.jpg out.mp4 --kind <вид> [--seconds N] [--channel X]
Виды: rasstoyanie · odna_doroga · granica_es · dolya · dve_mery · protiv · tvit · kto_podpishet · udar_zhivoy
Правила автора зашиты: текст внутри полей 5 %, ни одной надписи поверх другой, каждый элемент — движение с первого кадра."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 25
MX, MY = int(W * 0.05), int(H * 0.05)            # безопасные поля (его слово 26.12: ~5 мм)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FONTS = [os.path.join(ROOT, "dvizhok", "fonts"), os.path.join(HERE, "fonts"), "/usr/share/fonts/truetype/dejavu"]
BG = (14, 15, 18); INK = (236, 236, 232); GREY = (120, 122, 128); RED = (204, 34, 30); TEAL = (36, 178, 170); GOLD = (232, 180, 40); BLUE = (62, 96, 150)

def font(name, size):
    for d in FONTS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, int(size))
    return ImageFont.truetype(os.path.join("/usr/share/fonts/truetype/dejavu", "DejaVuSans-Bold.ttf"), int(size))
HEAD = "Oswald-Bold.ttf"; BODY = "DejaVuSans.ttf"; BODYB = "DejaVuSans-Bold.ttf"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / max(b - a, 1e-6))
def ease_out(x): return 1 - (1 - x) ** 3
def ease_out_expo(x): return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)
def ease_io(x): return x * x * (3 - 2 * x)

def text_fit(draw, xy, text, fname, size, max_w, fill, anchor="la", min_size=24):
    """кегль ужимается, пока строка не влезет в max_w — текст не уходит за поля никогда."""
    f = font(fname, size)
    while size > min_size and draw.textlength(text, font=f) > max_w:
        size -= 2; f = font(fname, size)
    draw.text(xy, text, font=f, fill=fill, anchor=anchor); return f

def plate(draw, box, fill=(0, 0, 0, 160), r=10):
    draw.rounded_rectangle(box, radius=r, fill=fill)

def rgba(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def over(base, layer): return Image.alpha_composite(base, layer)

# ───────── геоданные (Natural Earth 50m из движка)
_GEO = None
def geo():
    global _GEO
    if _GEO is None:
        for p in (os.path.join(ROOT, "dvizhok", "geo", "ne50.geojson"), os.path.join(HERE, "ne50.geojson")):
            if os.path.exists(p):
                _GEO = json.load(open(p, encoding="utf-8")); break
        else:
            _GEO = {"features": []}
    return _GEO

def polys(admin):
    out = []
    for f in geo()["features"]:
        if f["properties"].get("ADMIN") != admin: continue
        g = f["geometry"]
        if g["type"] == "Polygon": out += [g["coordinates"][0]]
        elif g["type"] == "MultiPolygon": out += [p[0] for p in g["coordinates"]]
    return out

class Okno:
    def __init__(self, lon0, lon1, lat0, lat1):
        # вписываем окно в кадр с поправкой на широту, без растяжения
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1
        k = math.cos(math.radians((lat0 + lat1) / 2))
        sx = W / ((lon1 - lon0) * k); sy = H / (lat1 - lat0); self.s = min(sx, sy); self.k = k
        self.cx, self.cy = (lon0 + lon1) / 2, (lat0 + lat1) / 2
    def xy(self, lon, lat):
        return (W / 2 + (lon - self.cx) * self.k * self.s, H / 2 - (lat - self.cy) * self.s)

def draw_country(layer, ok, admin, fill, outline=None, width=2):
    d = ImageDraw.Draw(layer)
    for ring in polys(admin):
        pts = [ok.xy(x, y) for x, y in ring]
        if len(pts) > 2:
            d.polygon(pts, fill=fill, outline=outline, width=width) if outline else d.polygon(pts, fill=fill)

def shared_border(admin_a, admin_b, ok, d_deg=0.12):
    """точки контура A, лежащие у контура B (общая граница) — цепочки для подсветки."""
    bpts = [(x, y) for ring in polys(admin_b) for x, y in ring if ok.lon0 - 1 <= x <= ok.lon1 + 1 and ok.lat0 - 1 <= y <= ok.lat1 + 1]
    bpts = bpts[::max(1, len(bpts) // 4000)]
    cells = {}
    for x, y in bpts: cells.setdefault((int(x / d_deg), int(y / d_deg)), []).append((x, y))
    def near(x, y):
        cx, cy = int(x / d_deg), int(y / d_deg)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for bx, by in cells.get((cx + i, cy + j), ()):
                    if (bx - x) ** 2 + (by - y) ** 2 <= d_deg * d_deg: return True
        return False
    chains = []
    for ring in polys(admin_a):
        cur = []
        for x, y in ring:
            if near(x, y): cur.append(ok.xy(x, y))
            else:
                if len(cur) > 2: chains.append(cur)
                cur = []
        if len(cur) > 2: chains.append(cur)
    return chains

def glow_line(layer, pts, color, width=8, k=1.0):
    if len(pts) < 2: return
    n = max(2, int(len(pts) * clamp(k))); p = pts[:n]
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.line(p, fill=color + (120,), width=width * 3, joint="curve")
    g = g.filter(ImageFilter.GaussianBlur(10)); layer.alpha_composite(g)
    ImageDraw.Draw(layer).line(p, fill=color + (255,), width=width, joint="curve")

def title(draw, text, y=None, size=64, fill=INK):
    text_fit(draw, (MX, MY if y is None else y), text, HEAD, size, W - 2 * MX, fill)

def kicker(draw, text, size=34, fill=GREY):
    text_fit(draw, (MX, H - MY), text, HEAD, size, W - 2 * MX, fill, anchor="ld")

# ───────── 1. расстояние на карте
def k_rasstoyanie(t, T):
    ok = Okno(36.95, 38.25, 48.30, 49.05)
    im = Image.new("RGBA", (W, H), BG + (255,))
    lay = rgba(); draw_country(lay, ok, "Ukraine", (30, 32, 38, 255)); im = over(im, lay)
    d = ImageDraw.Draw(im)
    for gx in range(MX, W - MX, 120): d.line([(gx, MY), (gx, H - MY)], fill=(26, 28, 33), width=1)
    for gy in range(MY, H - MY, 120): d.line([(MX, gy), (W - MX, gy)], fill=(26, 28, 33), width=1)
    cities = [("СЛАВЯНСК", 37.62, 48.85, GREY, 0.2), ("КРАМАТОРСК", 37.58, 48.72, INK, 0.5, "l"), ("ДРУЖКОВКА", 37.53, 48.62, RED, 0.9),
              ("КОНСТАНТИНОВКА", 37.71, 48.53, GREY, 1.3), ("ДОБРОПОЛЬЕ", 37.08, 48.46, GREY, 1.6)]
    for c in cities:
        name, lon, lat, col, t0 = c[:5]; side = c[5] if len(c) > 5 else "r"
        kk = ease_out(seg(t, t0, t0 + 0.4)); x, y = ok.xy(lon, lat)
        if kk <= 0: continue
        r = 10 * kk; d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        f = font(HEAD, 34 * kk + 1)
        if side == "l": d.text((x - 18, y - 20), name, font=f, fill=col, anchor="ra")
        else: d.text((x + 18, y - 20), name, font=f, fill=col)
    # пульс на Дружковке
    x, y = ok.xy(37.53, 48.62)
    for i in range(3):
        ph = ((t - 1.0) / 1.4 + i / 3) % 1.0
        if t > 1.0:
            r = 18 + 70 * ph; a = int(200 * (1 - ph))
            ring = rgba(); ImageDraw.Draw(ring).ellipse([x - r, y - r, x + r, y + r], outline=RED + (a,), width=4); im = over(im, ring)
    # растущая линия и счётчик
    kk = ease_io(seg(t, 2.0, 4.2)); x2, y2 = ok.xy(37.58, 48.72)
    if kk > 0:
        lay = rgba(); px, py = x + (x2 - x) * kk, y + (y2 - y) * kk
        glow_line(lay, [(x, y), (px, py)], RED, 7); im = over(im, lay); d = ImageDraw.Draw(im)
        km = 4.0 * kk; label = ("%.1f" % km).replace(".", ",") + " КМ"
        f = font(HEAD, 96); tw = d.textlength(label, font=f); bx = clamp(px + 40, MX, W - MX - tw - 40)
        plate(d, [bx - 20, py - 130, bx + tw + 20, py - 20]); d.text((bx, py - 125), label, font=f, fill=INK)
    d = ImageDraw.Draw(im); title(d, "ДРУЖКОВКА — КРАМАТОРСК: ЧЕТЫРЕ КИЛОМЕТРА")
    if t > 4.4: kicker(d, "ПО ДАННЫМ ПУТИНА · 2 500 ЗДАНИЙ ДРУЖКОВКИ ПОД КОНТРОЛЕМ РФ", fill=INK)
    return im

# ───────── 2. одна дорога
def k_odna_doroga(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    # река
    river = [(W * 0.56, -20), (W * 0.52, H * 0.25), (W * 0.47, H * 0.5), (W * 0.50, H * 0.75), (W * 0.45, H + 20)]
    d.line(river, fill=(40, 70, 100), width=150, joint="curve")
    # кварталы
    import random; rnd = random.Random(7)
    for bank, (x0, x1) in (("L", (MX, W * 0.40)), ("R", (W * 0.60, W - MX))):
        for _ in range(140):
            x = rnd.uniform(x0, x1 - 60); y = rnd.uniform(MY + 60, H - MY - 60); w = rnd.uniform(18, 50); h = rnd.uniform(14, 40)
            d.rectangle([x, y, x + w, y + h], fill=(44, 46, 52))
    # мосты
    bridges = [(H * 0.28, 1.4), (H * 0.52, 2.3), (H * 0.76, 3.2)]
    for i, (y, t0) in enumerate(bridges):
        xa, xb = W * 0.42, W * 0.60
        col = INK if t < t0 else (90, 40, 40)
        d.rectangle([xa, y - 9, xb, y + 9], fill=col)
        kk = ease_out_expo(seg(t, t0, t0 + 0.35))
        if kk > 0:
            cx, cy = (xa + xb) / 2, y; s = 46 * kk
            d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=RED, width=12); d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=RED, width=12)
    # единственная дорога (левый берег → на Днепр, вверх-влево)
    road = [(W * 0.36, H * 0.86), (W * 0.26, H * 0.62), (W * 0.18, H * 0.40), (W * 0.10, H * 0.14)]
    d.line(road, fill=(70, 72, 78), width=14, joint="curve")
    kk = ease_io(seg(t, 3.8, 5.0))
    if kk > 0:
        lay = rgba(); glow_line(lay, road, GOLD, 12, kk); im = over(im, lay); d = ImageDraw.Draw(im)
        # бегущие метки по дороге
        for j in range(6):
            ph = ((t * 0.35) + j / 6) % 1.0
            if ph < kk:
                n = ph * (len(road) - 1); i0 = int(n); fr = n - i0; i1 = min(i0 + 1, len(road) - 1)
                x = road[i0][0] + (road[i1][0] - road[i0][0]) * fr; y = road[i0][1] + (road[i1][1] - road[i0][1]) * fr
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=INK)
        f = font(HEAD, 44); d.text((W * 0.11 + 30, H * 0.14 - 10), "НА ДНЕПР", font=f, fill=GOLD)
    title(d, "ЗАПОРОЖЬЕ · ЛЕВЫЙ БЕРЕГ")
    if t > 3.4: kicker(d, "МОСТЫ ПОВРЕЖДЕНЫ · ВЫЕЗД — ОДНА ОБЪЕЗДНАЯ ДОРОГА", fill=INK)
    return im

# ───────── 3. граница ЕС — Россия уже есть
_BORDERS = {}
def k_granica_es(t, T):
    ok = Okno(17.5, 42.5, 43.5, 70.5)
    if not _BORDERS:
        for a in ("Finland", "Estonia", "Latvia", "Lithuania", "Poland"):
            _BORDERS[a] = shared_border(a, "Russia", ok)
        _BORDERS["Ukraine"] = [[ok.xy(x, y) for x, y in ring] for ring in polys("Ukraine")]
    im = Image.new("RGBA", (W, H), BG + (255,)); lay = rgba()
    eu = ("Finland", "Sweden", "Estonia", "Latvia", "Lithuania", "Poland", "Germany", "Denmark", "Czechia", "Slovakia", "Hungary", "Romania", "Bulgaria", "Austria", "Croatia", "Slovenia", "Greece", "Italy", "Netherlands", "Belgium", "France")
    for a in eu: draw_country(lay, ok, a, (38, 52, 78, 255), (60, 80, 115, 255), 1)
    for a in ("Norway", "Belarus", "Moldova", "Serbia", "Bosnia and Herzegovina", "Turkey", "United Kingdom"): draw_country(lay, ok, a, (30, 32, 38, 255), (46, 48, 54, 255), 1)
    draw_country(lay, ok, "Ukraine", (34, 36, 42, 255), (70, 72, 80, 255), 1)
    kk = seg(t, 0.2, 0.9); draw_country(lay, ok, "Russia", (int(60 + 40 * kk), 28, 28, 255), (120, 40, 40, 255), 1)
    im = over(im, lay)
    order = [("Finland", 1.2, "ФИНЛЯНДИЯ"), ("Estonia", 2.0, "ЭСТОНИЯ"), ("Latvia", 2.5, "ЛАТВИЯ"), ("Lithuania", 3.0, "ЛИТВА · КАЛИНИНГРАД"), ("Poland", 3.4, "ПОЛЬША · КАЛИНИНГРАД")]
    lay = rgba(); d = ImageDraw.Draw(lay); labels = []
    for a, t0, lab in order:
        k2 = ease_io(seg(t, t0, t0 + 0.6))
        if k2 <= 0: continue
        for ch in _BORDERS[a]: glow_line(lay, ch, GOLD, 7, k2)
        if _BORDERS[a]:
            x, y = _BORDERS[a][0][0]; labels.append((lab, x, y))
    im = over(im, lay); d = ImageDraw.Draw(im)
    f = font(HEAD, 30); used = []
    for lab, x, y in labels:
        tx = clamp(x + 24, MX, W - MX - d.textlength(lab, font=f)); ty = clamp(y - 18, MY + 90, H - MY - 90)
        while any(abs(ty - u) < 36 for u in used): ty += 38
        used.append(ty); plate(d, [tx - 8, ty - 4, tx + d.textlength(lab, font=f) + 8, ty + 34], (0, 0, 0, 170), 6); d.text((tx, ty), lab, font=f, fill=GOLD)
    k3 = seg(t, 4.6, 5.4)
    if k3 > 0:
        lay = rgba(); dl = ImageDraw.Draw(lay)
        for ring in _BORDERS["Ukraine"]:
            n = max(2, int(len(ring) * k3)); pts = ring[:n]
            for i in range(0, len(pts) - 1, 2): dl.line([pts[i], pts[i + 1]], fill=RED + (255,), width=5)
        im = over(im, lay); d = ImageDraw.Draw(im)
        x, y = ok.xy(31.5, 49.0); f2 = font(HEAD, 120); d.text((x, y), "?", font=f2, fill=RED, anchor="mm")
    d = ImageDraw.Draw(im); title(d, "ГРАНИЦА ЕС — РОССИЯ УЖЕ ЕСТЬ")
    if t > 5.0: kicker(d, "УКРАИНА В ЕС = ЕЩЁ ОДИН УЧАСТОК. КАКУЮ ГРАНИЦУ «НЕ ДОПУСКАТЬ»?", fill=INK)
    return im

# ───────── 4. доля на полосе
def k_dolya(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    title(d, "ДОНЕЦКАЯ ОБЛАСТЬ · ПОД КОНТРОЛЕМ ВСУ")
    kk = ease_out(seg(t, 0.6, 3.2)); val = 8.0 * kk
    x0, x1, y0, y1 = MX, W - MX, H * 0.46, H * 0.60
    d.rectangle([x0, y0, x1, y1], fill=(36, 38, 44))
    for i in range(0, 101, 10):
        x = x0 + (x1 - x0) * i / 100; d.line([(x, y1 + 6), (x, y1 + 26)], fill=GREY, width=3)
        f = font(HEAD, 26); d.text((x, y1 + 36), "%d" % i, font=f, fill=GREY, anchor="mt")
    xf = x0 + (x1 - x0) * val / 100
    d.rectangle([x0, y0, xf, y1], fill=RED)
    lay = rgba(); ImageDraw.Draw(lay).rectangle([xf - 6, y0 - 10, xf + 6, y1 + 10], fill=INK + (255,)); lay = lay.filter(ImageFilter.GaussianBlur(2)); im = over(im, lay); d = ImageDraw.Draw(im)
    big = ("%.1f" % val).replace(".", ",") + " %"; f = font(HEAD, 220); d.text((MX, H * 0.42), big, font=f, fill=INK, anchor="ld")
    f2 = font(HEAD, 40); d.text((W - MX, H * 0.42), "ОСТАЛЬНОЕ — ПОД КОНТРОЛЕМ РФ", font=f2, fill=GREY, anchor="rd")
    if t > 3.4: kicker(d, "ПО ОЦЕНКЕ ПУТИНА · ИНТЕРВЬЮ ЗАРУБИНУ · ДЕКАБРЬ 2026", fill=INK)
    return im

# ───────── 5. две меры времени
def k_dve_mery(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    title(d, "ДВЕ МЕРЫ ВРЕМЕНИ В ОДНОЙ НОВОСТИ")
    rows = [("ПЕРЕГОВОРЫ О «ВЕЧНОМ МИРЕ»", "ГОДЫ", 0.12, BLUE, H * 0.40), ("ДОРОГА ИЗ ЗАПОРОЖЬЯ", "ЧАСЫ", 1.0, RED, H * 0.70)]
    for lab, unit, speed, col, y in rows:
        f = font(HEAD, 44); d.text((MX, y - 80), lab, font=f, fill=INK); d.text((W - MX, y - 80), unit, font=f, fill=col, anchor="ra")
        d.rectangle([MX, y - 8, W - MX, y + 8], fill=(40, 42, 48))
        p = clamp(ease_io(seg(t, 0.5, 4.5)) * speed); x = MX + (W - 2 * MX) * p
        d.rectangle([MX, y - 8, x, y + 8], fill=col); d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=INK)
    if t > 4.6:
        kk = ease_out_expo(seg(t, 4.6, 5.0)); f = font(HEAD, int(96 * kk) + 1); d.text((W - MX, H * 0.70 + 50), "ВЫЕЗДА НЕТ", font=f, fill=RED, anchor="ra")
    if t > 5.2: kicker(d, "ЗАЯВКА НА АВТОБУС НЕ МОЖЕТ ЖДАТЬ ВЕЧНОСТЬ", fill=INK)
    return im

# ───────── 6. заявление против факта
def k_protiv(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    title(d, "БИЛЕЦКИЙ ОБ ОПЕРАЦИИ «ВИВАЛЬДИ»")
    k1 = ease_out_expo(seg(t, 0.3, 0.9)); x1 = -900 + (MX + 900) * k1
    plate(d, [x1, H * 0.30, x1 + 1100, H * 0.30 + 200], (40, 42, 48, 255), 14)
    f = font(HEAD, 72); d.text((x1 + 40, H * 0.30 + 30), "«ВИВАЛЬДИ» ЗАВЕРШЕНА", font=f, fill=INK)
    f2 = font(HEAD, 36); d.text((x1 + 40, H * 0.30 + 130), "ОКТЯБРЬ 2026", font=f2, fill=GREY)
    k2 = ease_out_expo(seg(t, 2.2, 2.7)); x2 = W + 100 - (W + 100 - (W - MX - 1180)) * k2
    if k2 > 0:
        plate(d, [x2, H * 0.58, x2 + 1180, H * 0.58 + 200], RED + (255,), 14)
        d.text((x2 + 40, H * 0.58 + 30), "«ВИВАЛЬДИ» ВОЗОБНОВЛЕНА", font=f, fill=INK); d.text((x2 + 40, H * 0.58 + 130), "ДЕКАБРЬ 2026 · +100 КМ²", font=f2, fill=INK)
    k3 = ease_io(seg(t, 3.0, 3.6))
    if k3 > 0: d.line([(MX + 30, H * 0.30 + 100), (MX + 30 + 1040 * k3, H * 0.30 + 100)], fill=RED, width=16)
    if t > 4.2: kicker(d, "ЧТО ТОГДА ИМЕННО ЗАВЕРШИЛИ? КАРТА DEEPSTATE ПЕРЕМЕНЫ НЕ ВИДИТ", fill=INK)
    return im

# ───────── 7. публикация без чужих клейм (наш твит)
def k_tvit(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    kk = ease_out(seg(t, 0.0, 0.6)); cw, ch = 1500, 760; cx, cy = W / 2, H / 2 + 20; s = 0.92 + 0.08 * kk
    box = [cx - cw * s / 2, cy - ch * s / 2, cx + cw * s / 2, cy + ch * s / 2]
    plate(d, box, (24, 26, 31, 255), 28); d.rounded_rectangle(box, radius=28, outline=(60, 64, 72), width=2)
    x0, y0 = box[0] + 48, box[1] + 44
    d.ellipse([x0, y0, x0 + 96, y0 + 96], fill=(70, 90, 130)); d.text((x0 + 48, y0 + 48), "АС", font=font(HEAD, 44), fill=INK, anchor="mm")
    d.text((x0 + 120, y0 + 6), "Андрей Сибига", font=font(BODYB, 40), fill=INK)
    d.ellipse([x0 + 120 + d.textlength("Андрей Сибига", font=font(BODYB, 40)) + 14, y0 + 14, x0 + 120 + d.textlength("Андрей Сибига", font=font(BODYB, 40)) + 44, y0 + 44], fill=(29, 155, 240))
    d.text((x0 + 120, y0 + 54), "@andrii_sybiha · МИД Украины", font=font(BODY, 30), fill=GREY)
    lines = ["Путин говорит о «вечном мире», но даёт понять, что намерен",
             "продолжать захват украинских земель. Он ссылается на Устав ООН",
             "и грубо нарушает его основные статьи.",
             "",
             "Это не вечный мир, а вечная российская ложь.",
             "",
             "2027 год должен стать годом ответственности России:",
             "спецтрибунал и Международная комиссия по компенсациям."]
    total = sum(len(l) + 1 for l in lines); n = int(total * ease_io(seg(t, 0.5, 4.6))); f = font(BODY, 38); y = y0 + 140; left = n
    for l in lines:
        take = l[:max(0, min(len(l), left))]; left -= len(l) + 1
        if take: d.text((x0, y), take, font=f, fill=INK)
        if 0 < left + len(l) + 1 <= len(l) + 1 and int(t * 3) % 2 == 0 and take == l[:len(take)] and len(take) < len(l) + 1:
            d.rectangle([x0 + d.textlength(take, font=f) + 4, y + 4, x0 + d.textlength(take, font=f) + 8, y + 42], fill=INK)
        y += 52
    d.text((x0, box[3] - 70), "13:02 · 25 дек. 2026", font=font(BODY, 30), fill=GREY)
    title(d, "ЧТО НАПИСАЛ ГЛАВА МИД УКРАИНЫ")
    return im

# ───────── 8. кто подпишет
def k_kto_podpishet(t, T):
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    kk = ease_out(seg(t, 0.0, 0.7)); pw, ph = 760, 900; px, py = W / 2 - pw / 2, H * 0.12 + (1 - kk) * 60
    d.rectangle([px, py, px + pw, py + ph], fill=(228, 224, 212)); d.rectangle([px + 10, py + 10, px + pw + 10, py + ph + 10], fill=None)
    d.text((px + pw / 2, py + 70), "СОГЛАШЕНИЕ О МИРЕ", font=font(HEAD, 48), fill=(40, 38, 36), anchor="mm")
    import random; rnd = random.Random(3)
    for i in range(14):
        y = py + 140 + i * 42; w = rnd.uniform(0.55, 0.9) * (pw - 120)
        vis = seg(t, 0.4 + i * 0.12, 0.6 + i * 0.12)
        if vis > 0: d.rectangle([px + 60, y, px + 60 + w * vis, y + 12], fill=(150, 146, 138))
    sy = py + ph - 120; d.text((px + 60, sy), "ПОДПИСЬ:", font=font(HEAD, 40), fill=(40, 38, 36))
    d.line([(px + 260, sy + 44), (px + pw - 60, sy + 44)], fill=(40, 38, 36), width=3)
    if int(t * 2) % 2 == 0 and t > 2.0: d.rectangle([px + 270, sy - 6, px + 276, sy + 40], fill=RED)
    for sx, t0 in ((W * 0.13, 2.6), (W * 0.87, 3.2)):
        k2 = ease_out(seg(t, t0, t0 + 0.5))
        if k2 <= 0: continue
        cy = H * 0.50; r = 80 * k2
        d.ellipse([sx - r, cy - r - 120, sx + r, cy + r - 120], fill=(50, 52, 58))
        d.rounded_rectangle([sx - 170 * k2, cy - 20, sx + 170 * k2, cy + 260], radius=60, fill=(50, 52, 58))
        d.text((sx, cy - 120), "?", font=font(HEAD, int(110 * k2) + 1), fill=RED, anchor="mm")
    title(d, "КТО ПОДПИШЕТ МИР?")
    if t > 4.2: kicker(d, "ПОЛНОМОЧИЯ, СУДЬИ, СЛЕДУЮЩИЙ ПРЕЗИДЕНТ: ЧЬЯ ПОДПИСЬ ПЕРЕЖИВЁТ СМЕНУ ВЛАСТИ", fill=INK)
    return im

# ───────── 9. удар словом по живому кадру
_A = None
def k_udar_zhivoy(t, T, src):
    global _A
    if _A is None:
        try: _A = Image.open(src).convert("RGB").resize((W, H))
        except Exception: _A = Image.new("RGB", (W, H), (50, 52, 58))
    z = 1.0 + 0.08 * (t / T); cw, ch = int(W / z), int(H / z); x0, y0 = (W - cw) // 2, (H - ch) // 2
    im = _A.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H)).convert("RGBA")
    kd = ease_io(seg(t, 1.0, 1.5)) * (1 - seg(t, 4.6, 5.2))
    if kd > 0:
        v = Image.new("L", (W, H), int(200 * kd)); vd = ImageDraw.Draw(v); vd.ellipse([W * 0.2, H * 0.15, W * 0.8, H * 0.85], fill=int(70 * kd)); v = v.filter(ImageFilter.GaussianBlur(160))
        dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); dark.putalpha(v); im = over(im, dark)
    ks = ease_out_expo(seg(t, 1.3, 1.75)) * (1 - seg(t, 4.6, 5.0))
    if ks > 0:
        sc = 1.6 - 0.6 * ks; f = font(HEAD, int(190 * sc)); d = ImageDraw.Draw(im)
        dx = 6 if 1.75 < t < 1.83 else 0
        for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4)): d.text((W / 2 + ox + dx, H / 2 + oy), "НАВСЕГДА", font=f, fill=(255, 255, 255, int(255 * ks)), anchor="mm")
        d.text((W / 2 + dx, H / 2), "НАВСЕГДА", font=f, fill=RED + (int(255 * ks),), anchor="mm")
    return im

KINDS = {"rasstoyanie": (k_rasstoyanie, 6.0), "odna_doroga": (k_odna_doroga, 6.5), "granica_es": (k_granica_es, 7.0), "dolya": (k_dolya, 5.5),
         "dve_mery": (k_dve_mery, 6.5), "protiv": (k_protiv, 6.0), "tvit": (k_tvit, 6.0), "kto_podpishet": (k_kto_podpishet, 6.0), "udar_zhivoy": (k_udar_zhivoy, 5.5)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]
    src_a, out = (pos[0] if pos else "A.jpg"), (pos[2] if len(pos) > 2 else "out.mp4")
    kind = a[a.index("--kind") + 1] if "--kind" in a else "dolya"
    fn, T = KINDS[kind]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    n = int(T * FPS)
    for i in range(n):
        t = i / FPS
        im = fn(t, T, src_a) if kind == "udar_zhivoy" else fn(t, T)
        ff.stdin.write(im.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out, "%.1f с" % T)

if __name__ == "__main__":
    main()
