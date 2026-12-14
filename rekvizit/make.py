"""РЕКВИЗИТ КОЛЛАЖА — вырезка предметов из свободных снимков (14.12.2026).
Читает spisok.json [{"name","url","license","author"}], качает, режет фон
rembg (общая модель isnet-general-use — не человеческая), обрезает по
контуру, кладёт out/<name>.png + out/<name>.json (источник, лицензия) и
лист out/LIST.jpg. Считается ТОЛЬКО на раннере GitHub."""
import json, os, sys, urllib.request, io
from PIL import Image, ImageDraw
from rembg import new_session, remove

UA = {"User-Agent": "videoryad-rekvizit/1.0 (cptand@gmail.com)"}
spisok = json.load(open("spisok.json", encoding="utf-8"))
os.makedirs("out", exist_ok=True)
sess = new_session("isnet-general-use")
tiles = []
for it in spisok:
    name, url = it["name"], it["url"].split("?")[0]
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.thumbnail((2400, 2400), Image.LANCZOS)
        cut = remove(im, session=sess, alpha_matting=False)
        a = cut.split()[3]
        bb = a.point(lambda v: 255 if v > 20 else 0).getbbox()
        if not bb:
            print("!!", name, "маска пустая"); continue
        cut = cut.crop(bb)
        cov = sum(a.crop(bb).histogram()[128:]) / float(cut.size[0] * cut.size[1])
        cut.save(f"out/{name}.png")
        json.dump({"name": name, "url": url, "license": it.get("license", ""),
                   "author": it.get("author", ""), "size": cut.size,
                   "coverage": round(cov, 3)}, open(f"out/{name}.json", "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print("ok", name, cut.size, "заполнение %.2f" % cov)
        t = Image.new("RGB", (400, 300), (40, 40, 44)); c = cut.copy(); c.thumbnail((380, 260))
        t.paste(c, ((400 - c.size[0]) // 2, (280 - c.size[1]) // 2), c)
        ImageDraw.Draw(t).text((6, 282), f"{name} {cut.size[0]}x{cut.size[1]} {cov:.2f}", fill=(255, 230, 0))
        tiles.append(t)
    except Exception as e:
        print("!!", name, type(e).__name__, e)
if tiles:
    cols = 4; rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (400 * cols, 300 * rows), (20, 20, 22))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * 400, (i // cols) * 300))
    sheet.save("out/LIST.jpg", quality=85)
print("готово:", len(tiles), "из", len(spisok))
