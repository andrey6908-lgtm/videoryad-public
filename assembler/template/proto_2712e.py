#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ночные прототипы 27.12, семья Д — ПЕРЕХОДЫ И АКЦЕНТЫ на живых кадрах A.jpg → B.jpg (10)."""
import math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto_2612 import (W, H, FPS, MX, MY, BG, INK, GREY, RED, TEAL, GOLD, BLUE, font, HEAD, clamp, seg, ease_out, ease_out_expo, ease_io, text_fit, plate, rgba, over, Okno, polys)
_A = _B = None
def frames(src_a, src_b):
    global _A, _B
    if _A is None:
        try: _A = Image.open(src_a).convert("RGB").resize((W, H))
        except Exception: _A = Image.new("RGB", (W, H), (50, 52, 58))
        try: _B = Image.open(src_b).convert("RGB").resize((W, H))
        except Exception: _B = Image.new("RGB", (W, H), (30, 40, 60))
    return _A, _B
def kb(im, t, T, z0=1.0, z1=1.06):
    z = z0 + (z1 - z0) * (t / T); cw, ch = int(W / z), int(H / z); x0, y0 = (W - cw) // 2, (H - ch) // 2
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H))

def k_shtorka_karta(t, T, A, B):
    a = kb(A, t, T).convert("RGBA"); b = kb(B, t, T, 1.08, 1.0).convert("RGBA"); k = ease_io(seg(t, 1.2, 2.8))
    if k <= 0: return a
    ok = Okno(20.0, 42.0, 43.0, 53.5); mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
    for ring in polys("Ukraine"):
        pts = [((x - W / 2) * (0.3 + 4.0 * k) + W / 2, (y - H / 2) * (0.3 + 4.0 * k) + H / 2) for x, y in (ok.xy(px, py) for px, py in ring)]
        if len(pts) > 2: md.polygon(pts, fill=255)
    out = Image.composite(b, a, mask); d = ImageDraw.Draw(out)
    if 0 < k < 1:
        edge = mask.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(3)); gl = Image.new("RGBA", (W, H), GOLD + (255,)); gl.putalpha(edge); out = over(out, gl)
    return out

def k_vspyshka_zagolovok(t, T, A, B):
    base = kb(A if t < 1.5 else B, t, T).convert("RGBA"); k = seg(t, 1.3, 1.5) * (1 - seg(t, 1.5, 2.2))
    if k > 0: base = over(base, Image.new("RGBA", (W, H), (255, 255, 255, int(255 * k))))
    kz = ease_out_expo(seg(t, 1.6, 2.1)) * (1 - seg(t, 4.6, 5.0)); d = ImageDraw.Draw(base)
    if kz > 0:
        f = font(HEAD, int(150 * (1.4 - 0.4 * kz)))
        for ox, oy in ((-3, 0), (3, 0), (0, -3), (0, 3)): d.text((W / 2 + ox, H * 0.5 + oy), "ВЕЧНЫЙ МИР", font=f, fill=(0, 0, 0, int(200 * kz)), anchor="mm")
        d.text((W / 2, H * 0.5), "ВЕЧНЫЙ МИР", font=f, fill=(255, 255, 255, int(255 * kz)), anchor="mm")
    return base

def k_razrez_diagonal(t, T, A, B):
    a = kb(A, t, T).convert("RGBA"); b = kb(B, t, T, 1.08, 1.0).convert("RGBA"); k = ease_io(seg(t, 1.4, 2.6))
    if k <= 0: return a
    out = b.copy(); top = Image.new("L", (W, H), 0); ImageDraw.Draw(top).polygon([(0, 0), (W, 0), (W, H * 0.25), (0, H * 0.75)], fill=255); bot = ImageChops.invert(top)
    sh = int(W * k * 1.2); pa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pa.paste(a, (-sh, int(-sh * 0.5)), top); pb = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pb.paste(a, (sh, int(sh * 0.5)), bot)
    out = over(over(out, pa), pb)
    if k < 1: ImageDraw.Draw(out).line([(0 - sh, H * 0.75 - sh * 0.5), (W - sh, H * 0.25 - sh * 0.5)], fill=INK, width=6)
    return out

def k_stroka_data(t, T, A, B):
    base = kb(A, t, T).convert("RGBA"); d = ImageDraw.Draw(base); k = ease_out_expo(seg(t, 0.4, 0.9)); ko = ease_io(seg(t, 4.2, 4.8))
    x = -900 + (MX + 900) * k + (W + 100) * ko; y = H * 0.14; f = font(HEAD, 44)
    txt = "25 ДЕКАБРЯ 2026 · ЗАПОРОЖЬЕ"; tw = d.textlength(txt, font=f)
    plate(d, [x, y, x + tw + 60, y + 80], (0, 0, 0, 200), 8); d.rectangle([x, y, x + 12, y + 80], fill=RED); d.text((x + 36, y + 40), txt, font=f, fill=INK, anchor="lm")
    return base

def k_sboy_pomekhi(t, T, A, B):
    k = seg(t, 1.4, 2.0) * (1 - seg(t, 2.0, 2.5)); src = A if t < 1.95 else B; base = kb(src, t, T).convert("RGBA")
    if k <= 0: return base
    rnd = random.Random(int(t * 40)); out = base.copy()
    for _ in range(int(14 * k)):
        y = rnd.randint(0, H - 40); h = rnd.randint(6, 40); dx = rnd.randint(-80, 80); strip = base.crop((0, y, W, y + h)); out.paste(strip, (dx, y))
    r, g, b_, a = out.split(); out = Image.merge("RGBA", (r.transform(r.size, Image.AFFINE, (1, 0, 6 * k, 0, 1, 0)), g, b_.transform(b_.size, Image.AFFINE, (1, 0, -6 * k, 0, 1, 0)), a))
    return out

def k_list_perevorot(t, T, A, B):
    a = kb(A, t, T); b = kb(B, t, T, 1.06, 1.0); k = ease_io(seg(t, 1.2, 2.6)); out = Image.new("RGBA", (W, H), BG + (255,))
    if k <= 0: return a.convert("RGBA")
    if k >= 1: return b.convert("RGBA")
    ang = k * math.pi; sx = abs(math.cos(ang)); src = a if k < 0.5 else b.transpose(Image.FLIP_LEFT_RIGHT) if False else (a if k < 0.5 else b)
    w = max(2, int(W * sx)); im = src.resize((w, H)); x0 = (W - w) // 2
    shade = Image.new("RGBA", (w, H), (0, 0, 0, int(140 * (1 - sx)))); out.paste(im, (x0, 0)); out = over(out, Image.new("RGBA", (W, H), (0, 0, 0, 0)))
    out.alpha_composite(shade, (x0, 0)); return out

def k_schetchik_roll(t, T, A, B):
    base = kb(A, t, T).convert("RGBA"); kd = ease_io(seg(t, 0.4, 1.0)); base = over(base, Image.new("RGBA", (W, H), (0, 0, 0, int(150 * kd)))); d = ImageDraw.Draw(base)
    target = 2500; k = ease_out(seg(t, 0.8, 3.6)); val = int(target * k); s = "%d" % val; f = font(HEAD, 300); cw = 180; x0 = W / 2 - cw * len(s) / 2
    for i, ch in enumerate(s):
        bx = x0 + i * cw; plate(d, [bx, H * 0.30, bx + cw - 10, H * 0.66], (20, 22, 26, 230), 14)
        off = ((t * 9) % 1.0) * 40 if k < 1 and i >= len(s) - 2 else 0; d.text((bx + (cw - 10) / 2, H * 0.48 - off), ch, font=f, fill=INK, anchor="mm")
    d.text((W / 2, H * 0.76), "ЗДАНИЙ ДРУЖКОВКИ ПОД КОНТРОЛЕМ РФ", font=font(HEAD, 44), fill=GOLD, anchor="mm")
    return base

def k_pechat_zagolovka(t, T, A, B):
    base = kb(A, t, T).convert("RGBA"); d = ImageDraw.Draw(base); txt = "ПУТИН: ПОЛНОМОЧИЯ ЗЕЛЕНСКОГО ИСТЕКЛИ"; n = int(len(txt) * ease_io(seg(t, 0.5, 3.0))); f = font(HEAD, 60)
    y = H * 0.70; tw = d.textlength(txt, font=f); plate(d, [MX, y - 16, MX + tw + 60, y + 76], (0, 0, 0, 200), 8); d.text((MX + 24, y + 30), txt[:n], font=f, fill=INK, anchor="lm")
    if n < len(txt) and int(t * 6) % 2 == 0: cx = MX + 24 + d.textlength(txt[:n], font=f); d.rectangle([cx + 4, y + 2, cx + 10, y + 58], fill=RED)
    return base

def k_fokus_ramka(t, T, A, B):
    base = kb(A, t, T).convert("RGBA"); k = ease_io(seg(t, 0.6, 2.0)); cx, cy = W * 0.5, H * 0.45; bw, bh = W * (1 - 0.72 * k), H * (1 - 0.72 * k)
    mask = Image.new("L", (W, H), int(170 * k)); ImageDraw.Draw(mask).rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], fill=0); dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); dark.putalpha(mask); base = over(base, dark); d = ImageDraw.Draw(base)
    L = 46
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx + sx * bw / 2, cy + sy * bh / 2; d.line([(x, y), (x - sx * L, y)], fill=GOLD, width=6); d.line([(x, y), (x, y - sy * L)], fill=GOLD, width=6)
    if k >= 1: d.text((cx, cy + bh / 2 + 50), "ПОДПИСЬ ПОД ДОКУМЕНТОМ", font=font(HEAD, 40), fill=GOLD, anchor="mm")
    return base

def k_strelka_ukazatel(t, T, A, B):
    base = kb(A, t, T).convert("RGBA"); d = ImageDraw.Draw(base); k = ease_out_expo(seg(t, 0.6, 1.3)); tx, ty = W * 0.56, H * 0.42; sx, sy = W * 0.90, H * 0.80
    ex, ey = sx + (tx - sx) * k, sy + (ty - sy) * k; d.line([(sx, sy), (ex, ey)], fill=GOLD, width=10)
    if k >= 1:
        ang = math.atan2(ty - sy, tx - sx); d.polygon([(tx, ty), (tx - 36 * math.cos(ang - 0.5), ty - 36 * math.sin(ang - 0.5)), (tx - 36 * math.cos(ang + 0.5), ty - 36 * math.sin(ang + 0.5))], fill=GOLD)
        f = font(HEAD, 40); txt = "ТЕКСТ СОГЛАШЕНИЯ"; tw = d.textlength(txt, font=f); plate(d, [sx - tw - 60, sy + 10, sx + 10, sy + 70], (0, 0, 0, 200), 8); d.text((sx - 20, sy + 40), txt, font=f, fill=GOLD, anchor="rm")
    return base

KINDS = {"shtorka_karta": (k_shtorka_karta, 4.5), "vspyshka_zagolovok": (k_vspyshka_zagolovok, 5.5), "razrez_diagonal": (k_razrez_diagonal, 4.5), "stroka_data": (k_stroka_data, 5.5), "sboy_pomekhi": (k_sboy_pomekhi, 4.0),
         "list_perevorot": (k_list_perevorot, 4.5), "schetchik_roll": (k_schetchik_roll, 5.0), "pechat_zagolovka": (k_pechat_zagolovka, 5.0), "fokus_ramka": (k_fokus_ramka, 5.0), "strelka_ukazatel": (k_strelka_ukazatel, 4.5)}

def main():
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith("--")]; src_a = pos[0] if pos else "A.jpg"; src_b = pos[1] if len(pos) > 1 else "B.jpg"; out = pos[2] if len(pos) > 2 else "out.mp4"
    kind = a[a.index("--kind") + 1] if "--kind" in a else list(KINDS)[0]; fn, T = KINDS[kind]; A, B = frames(src_a, src_b)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): ff.stdin.write(fn(i / FPS, T, A, B).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("готово:", out)

if __name__ == "__main__":
    main()
