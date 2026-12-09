
# Pixel Art Generator

## Öğrenci Bilgileri

- Ad: Yiğit Alp
- Soyad: Öztürk
- Öğrenci Numarası: 26360859046

## Proje Konusu

Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap)

# Proje Hakkında

Bu proje, Python programlama dili kullanılarak geliştirilmiş bir Pixel Art Generator uygulamasıdır. Program, kullanıcıdan aldığı RGB renk değerleri ve görsel boyutlarıyla PPM formatında dijital görüntüler oluşturur.

Proje kapsamında dijital görüntülerin piksel yapısı, RGB renk modeli ve PPM dosya formatı uygulamalı olarak ele alınmıştır.

## Projenin Özellikleri

Program üç farklı desen oluşturabilir:

Satranç Tahtası: Kullanıcının belirlediği iki renk kullanılarak dönüşümlü karelerden oluşan bir desen oluşturulur.

Renkli Bayrak: Kullanıcının belirlediği üç farklı renk kullanılarak yatay şeritlerden oluşan bir görüntü oluşturulur.

Gradyan: İki renk arasında kademeli renk geçişi oluşturulur.

## Kullanılan Teknolojiler

Python 3.14.7

RGB renk modeli

PPM (P3) görüntü formatı

## Programın Genel Yapısı

Program, kullanıcıdan alınan bilgiler doğrultusunda seçilen desene uygun bir PPM görüntüsü oluşturacak şekilde düzenlenmiştir. İlk olarak kullanıcıdan desen seçimi alınır. Ardından seçilen desene göre gerekli renk ve görsel boyutları belirlenir. İlgili algoritma kullanılarak piksellerin RGB değerleri hesaplanır ve iç içe döngüler yardımıyla PPM dosyasına yazılır. Programda renk ve boyut girişlerini kontrol etmek amacıyla ayrı fonksiyonlar kullanılmıştır. Böylece kodun daha düzenli, okunabilir ve yönetilebilir olması sağlanmıştır.

## Kullanılan Fonksiyonlar

renk_al(): Kullanıcıdan 0–255 aralığında RGB renk değerleri alır. Geçersiz girişlerde yeniden değer istenmesini sağlar.

boyut_al(): Görüntünün genişlik ve yükseklik değerlerini alır. Boyutların 1–1000 arasında olmasını kontrol eder.

## Programın Çalıştırılması

Öncelikle Python 3.14.7 kurulu olmalıdır.

Proje dosyasının bulunduğu klasörde terminal açılarak aşağıdaki komut çalıştırılır:

python src/proje.py

Program açıldığında kullanıcıdan oluşturmak istediği desen seçilir. Ardından gerekli RGB renk değerleri ve görsel boyutları girilir.

Oluşturulan görüntü, programın bulunduğu klasöre resim.ppm adıyla kaydedilir.

## Algoritmik Mantık

Satranç Tahtası: Piksel koordinatları kullanılarak her 10 piksellik bölgede renkler dönüşümlü olarak belirlenir. Bu işlem (x // 10 + y // 10) % 2 formülüyle gerçekleştirilir.

Renkli Bayrak: Görüntünün yüksekliği üç bölüme ayrılır. Her bölümde kullanıcı tarafından belirlenen farklı bir RGB rengi kullanılır.

Gradyan: İki renk arasındaki RGB değerleri, yatay koordinata bağlı olarak hesaplanır. Böylece soldan sağa doğru kademeli bir renk geçişi elde edilir.

## Dosya Formatı

Oluşturulan görüntüler PPM P3 formatında kaydedilir. Dosyada sırasıyla format bilgisi, görüntü boyutları, maksimum renk değeri ve piksellere ait RGB değerleri bulunur.

## Proje Dosyaları

src/proje.py: Ana Python programı.

proje.py: Ana Python programı.(yedek olarak duruyor)

sunum.pdf: Projenin teorik ve uygulamalı anlatımını içeren sunum.

README.md: Proje açıklaması ve kullanım bilgileri.

resim.ppm: Program tarafından oluşturulan örnek görüntü çıktısı.
