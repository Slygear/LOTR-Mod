#!/usr/bin/env python3
"""LOTR destelerini üretir: python tools/build.py   (gereken: pip install pillow)

kaynak/<id>.png|jpg|jpeg|webp varsa 512x512 kırpar, yoksa isimli geçici kart çizer.
İkon adları ve kart listeleri: tools/decks.py
"""
import json
import unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

from decks import DECKS

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "kaynak"
SIZE = 512

def source(name):
    found = [p for p in sorted(SRC.iterdir())
             if p.stem == name and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
    if len(found) > 1:
        raise SystemExit(f"Aynı isimde birden fazla resim: {[p.name for p in found]}")
    return found[0] if found else None


def crop(path):
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im).convert("RGBA")
        # Portrelerde yüz üstte olur; kırpmayı biraz yukarıdan al.
        return ImageOps.fit(im, (SIZE, SIZE), Image.Resampling.LANCZOS, centering=(0.5, 0.25))


def load_font(size):
    """Türkçe harfleri olan bir sistem fontu; yoksa None."""
    for name in ("arial.ttf", "Arial.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return None


def placeholder(text, color):
    im = Image.new("RGBA", (SIZE, SIZE), color)
    d = ImageDraw.Draw(im)
    d.rectangle((20, 20, SIZE - 21, SIZE - 21), outline="#f1e8d2", width=4)
    text, size = text.replace(" ", "\n"), 92
    if load_font(size) is None:  # Pillow'un kendi fontunda aksanlı harf yok
        text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    while True:
        font = load_font(size) or ImageFont.load_default(size)
        box = d.multiline_textbbox((0, 0), text, font=font, align="center", spacing=14)
        if box[2] - box[0] <= SIZE - 90:
            break
        size -= 2
    d.multiline_text(((SIZE - box[0] - box[2]) / 2, (SIZE - box[1] - box[3]) / 2), text,
                     font=font, fill="#f1e8d2", align="center", spacing=14)
    return im


def same(text):
    # Sürüm, oyunun dili ne olursa olsun kendi dilinde görünsün.
    return {"en": text, "tr": text}


def build(deck, lang):
    out = ROOT / lang / deck["folder"][lang]
    (out / "img").mkdir(parents=True, exist_ok=True)
    items, missing = [], []
    for cid, en, tr, color in deck["cards"]:
        name = {"en": en, "tr": tr}[lang]
        src = source(cid)
        if not src:
            missing.append(cid)
        (crop(src) if src else placeholder(name, color)).save(out / "img" / f"{cid}.png")
        items.append({"id": cid, "image": f"img/{cid}.png", "name": same(name)})

    src = source(deck["icon"])
    (crop(src) if src else placeholder(deck["icon_text"][lang], "#2d3b2a")).save(out / "icon.png")

    pack = {
        "schema": 2,
        "id": f"{deck['id']}-{lang}",
        "language": lang,
        "title": same(deck["title"][lang]),
        "tags": [],
        "cover": "",
        "icon": "icon.png",
        "iconAuto": False,
        "items": items,
        "iconCards": deck["icon_cards"],
        "iconPick": deck["icon_cards"],
        "noCopy": False,
    }
    (out / "pack.json").write_text(
        json.dumps(pack, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(items)} kart hazır")
    if missing:
        print(f"  Resim bekleyen {len(missing)} kart: " + ", ".join(missing))


def main():
    SRC.mkdir(exist_ok=True)
    names = [c[0] for d in DECKS for c in d["cards"]] + [d["icon"] for d in DECKS]
    if len(names) != len(set(names)):
        raise SystemExit("Aynı id birden fazla kez kullanılmış: tools/decks.py")
    for p in SRC.iterdir():
        if not p.name.startswith(".") and p.stem not in names:
            print(f"UYARI: {p.name} hiçbir karta uymuyor, atlandı")
    for deck in DECKS:
        for lang in ("tr", "en"):
            build(deck, lang)


if __name__ == "__main__":
    main()
