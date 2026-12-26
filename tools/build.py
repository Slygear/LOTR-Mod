#!/usr/bin/env python3
"""LOTR paketini üretir: python tools/build.py   (gereken: pip install pillow)

kaynak/<id>.png|jpg|jpeg|webp varsa 512x512 kırpar, yoksa isimli geçici kart çizer.
kaynak/icon.* varsa paket ikonu olur.
"""
import json
import unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "kaynak", ROOT / "lotr"
SIZE = 512

# (id, İngilizce, Türkçe, geçici kart rengi)
CARDS = [
    ("frodo_baggins", "Frodo Baggins", "Frodo Baggins", "#4f6b3a"),
    ("samwise_gamgee", "Samwise Gamgee", "Samwise Gamgee", "#4f6b3a"),
    ("merry_brandybuck", "Merry Brandybuck", "Merry Brandybuck", "#4f6b3a"),
    ("pippin_took", "Pippin Took", "Pippin Took", "#4f6b3a"),
    ("bilbo_baggins", "Bilbo Baggins", "Bilbo Baggins", "#4f6b3a"),
    ("gandalf", "Gandalf", "Gandalf", "#59616e"),
    ("saruman", "Saruman", "Saruman", "#59616e"),
    ("radagast", "Radagast", "Radagast", "#59616e"),
    ("aragorn", "Aragorn", "Aragorn", "#2f5573"),
    ("boromir", "Boromir", "Boromir", "#2f5573"),
    ("faramir", "Faramir", "Faramir", "#2f5573"),
    ("denethor", "Denethor", "Denethor", "#2f5573"),
    ("theoden", "Théoden", "Théoden", "#8a6424"),
    ("eowyn", "Éowyn", "Éowyn", "#8a6424"),
    ("eomer", "Éomer", "Éomer", "#8a6424"),
    ("grima_wormtongue", "Gríma Wormtongue", "Gríma Solucandil", "#8a6424"),
    ("legolas", "Legolas", "Legolas", "#2b6f68"),
    ("arwen", "Arwen", "Arwen", "#2b6f68"),
    ("elrond", "Elrond", "Elrond", "#2b6f68"),
    ("galadriel", "Galadriel", "Galadriel", "#2b6f68"),
    ("gimli", "Gimli", "Gimli", "#7a4030"),
    ("treebeard", "Treebeard", "Ağaçsakal", "#4d4a2b"),
    ("gollum", "Gollum", "Gollum", "#443a52"),
    ("sauron", "Sauron", "Sauron", "#6e2323"),
]
ICON_CARDS = ["gandalf", "frodo_baggins", "aragorn", "legolas"]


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


def main():
    SRC.mkdir(exist_ok=True)
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    known = {c[0] for c in CARDS} | {"icon"}
    for p in SRC.iterdir():
        if not p.name.startswith(".") and p.stem not in known:
            print(f"UYARI: {p.name} hiçbir karaktere uymuyor, atlandı")

    items, missing = [], []
    for cid, en, tr, color in CARDS:
        src = source(cid)
        if not src:
            missing.append(cid)
        (crop(src) if src else placeholder(tr, color)).save(OUT / "img" / f"{cid}.png")
        items.append({"id": cid, "image": f"img/{cid}.png", "name": {"en": en, "tr": tr}})

    src = source("icon")
    (crop(src) if src else placeholder("LOTR", "#2d3b2a")).save(OUT / "icon.png")

    pack = {
        "schema": 2,
        "id": "deck-lotr",
        "language": "tr",
        "title": {"en": "The Lord of the Rings", "tr": "Yüzüklerin Efendisi"},
        "tags": [],
        "cover": "",
        "icon": "icon.png",
        "iconAuto": False,
        "items": items,
        "iconCards": ICON_CARDS,
        "iconPick": ICON_CARDS,
        "noCopy": False,
    }
    (OUT / "pack.json").write_text(
        json.dumps(pack, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
    print(f"{len(items)} kart hazır: {OUT}")
    if missing:
        print(f"Resim bekleyen {len(missing)} kart: " + ", ".join(missing))


if __name__ == "__main__":
    main()
