# LOTR-Mod

[Türkçe](#türkçe) · [English](#english)

| İçerik / Content | Türkçe | English | İkon / Icon |
|---|---|---|---|
| Karakterler / Characters | `tr/lotr-karakterler/` | `en/lotr-characters/` | `kaynak/icon.png` |
| Yerler / Places | `tr/lotr-yerler/` | `en/lotr-places/` | `kaynak/icon_yerler.png` |
| Yaratıklar ve eşyalar / Creatures & items | `tr/lotr-yaratiklar-esyalar/` | `en/lotr-creatures-items/` | `kaynak/icon_yaratiklar.png` |

## Türkçe

Her destede 24 kart var. Her sürüm, oyunun dilinden bağımsız olarak kendi dilini gösterir.

1. Resmi `kaynak/` klasörüne kartın id'siyle koy: `kaynak/gandalf.jpg`
   (png, jpg, jpeg, webp). Id'ler `tools/decks.py` içinde.
   Bir resim iki dil sürümüne de girer.
2. Paket ikonu için tablodaki dosya adını kullan.
3. Çalıştır:

       pip install pillow
       python tools/build.py

Resimler 512x512 kırpılır. Resmi olmayan kartlar isimli geçici kart olur.
İçeriği `tools/decks.py` ile değiştir; `tr/` ve `en/` her çalıştırmada yeniden yazılır.

`workshop.json` bilerek yok: örnek moddaki dosya o modun Workshop numarasını taşıyor, kopyalama.

## English

Each deck has 24 cards. Each version shows its own language whatever the game language is.

1. Put an image in `kaynak/` named after the card id: `kaynak/gandalf.jpg`
   (png, jpg, jpeg, webp). Ids are in `tools/decks.py`.
   One image is used in both language versions.
2. For the pack icon, use the file name in the table.
3. Run:

       pip install pillow
       python tools/build.py

Images are cropped to 512x512. Cards without an image get a temporary name card.
Change content in `tools/decks.py`; `tr/` and `en/` are rewritten on every run.

`workshop.json` is left out on purpose: the one in the sample mod holds that mod's Workshop number, so don't copy it.
