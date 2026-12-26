# LOTR-Mod

Yüzüklerin Efendisi karakter destesi (24 kart, Türkçe + İngilizce).
Oyuna girecek klasör: `lotr/`.

## Resim ekleme

1. Resmi `kaynak/` klasörüne karakterin id'siyle koy: `kaynak/gandalf.jpg`
   (png, jpg, jpeg, webp). Id'ler `tools/build.py` içindeki `CARDS` listesinde.
2. Paket ikonu için: `kaynak/icon.png`
3. Çalıştır:

       pip install pillow
       python tools/build.py

Resimler otomatik 512x512 kırpılır. Resmi olmayan kartlar isimli geçici kart olur.
Karakter eklemek, çıkarmak veya isim değiştirmek için `CARDS` listesini düzenle.
`lotr/` her çalıştırmada yeniden üretilir; elle düzenleme.

## Workshop

`lotr/` içinde bilerek `workshop.json` yok. Örnek moddaki dosya, o modun
Workshop numarasını taşıyor; kopyalama. Kendi numaran ilk yüklemede oluşur.
