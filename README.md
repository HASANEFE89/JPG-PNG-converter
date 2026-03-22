
Bu proje, JPG ve PNG formatları arasında dönüşüm yapabilen basit bir Python programıdır. Komut satırı üzerinden çalışmaktadır..

## ne işe yarar

* Bir resim dosyasını alır(bilgisayar üzerinideki adresi vasıtasyıla resim sisteme girilir)
* JPG veya PNG formatına dönüştürür
* Belirtilen konuma kaydeder(yeni bir adres belirtilmeli)

## gereksinimler

* Python kurulu olmalı
* Pillow kütüphanesi

Pillow yüklemek için:

```id="1w8j7o"
pip install Pillow
```

## nasıl kullanılır

Programı çalıştır:

```id="l9q2zr"
python main.py
```

Giriş dosyasının adresini gir
   Örnek:

```id="3a7p1v"
C:\Users\(Kullanıcı)\Desktop\image.png
```

çıkış dosyasının adresini gir
   Örnek:

```id="b7g2xf"
C:\Users\(Kullanıcı)\Desktop\image.jpg
```

program resmi dönüştürüp kaydeder

## önemli notlar

-Sadece JPG ve PNG formatları desteklenir
-Giriş dosyası bulunmalıdır
-Çıkış dosyasının uzantısı .jpg, .jpeg veya .png olmalıdır

## dosyalar

* `main.py` → kullanıcıdan veri alır
* `converter.py` → dönüştürme işlemini yapar

## Örnek

Giriş:

```id="1y7k0m"
image.png
```

Çıkış:

```id="x3n8qt"
image.jpg
``'
