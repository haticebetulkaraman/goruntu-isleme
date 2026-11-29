import cv2          # OpenCV kütüphanesini içe aktarır (görüntü okuma, çizim ve pencere gösterme işlemleri için).
import numpy as np    # NumPy kütüphanesini 'np' takma adıyla içe aktarır (görüntüleri sayısal matris olarak temsil etmek için).

YOL = "resim/renk2.gif"       # Okunacak görüntü dosyasının yolunu değişkene atar.

gorsel = cv2.imread(YOL)    # Belirtilen yoldaki dosyayı okur ve NumPy dizisi olarak döndürür (dosya yoksa veya okunamazsa None döner).

if gorsel is None:          # Görüntü okunamadıysa (None ise) alternatif test görüntüsü oluşturma bloğuna girer.
    print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın")  # Dosyanın okunamadığını belirten uyarı mesajını ekrana yazdırır.
    gorsel = np.zeros((300, 400, 3), dtype=np.uint8)  # 300 satır (yükseklik), 400 sütun (genişlik), 3 kanal (BGR) ve 0-255 tam sayı (uint8) tipinde siyah bir matris oluşturur.
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1) # Sol üst (50,50)'den sağ alt (350,250)'ye BGR=(0,165,255) (turuncu) renkte içi dolu (-1) dikdörtgen çizer.
    cv2.circle(gorsel, (200, 150), 60, (0, 255, 0)) # Merkezi (200,150) ve yarıçapı 60 olan çember çizer. (Not: BGR'de (0, 255, 0) aslında yeşildir; kalınlık verilmediği için varsayılan 1 piksel kenarlı çizilir.)

# Resmin Künyesini elde etme (Görüntünün temel matris ve boyut bilgilerini alma bölümü)

yukseklik, genislik, kanal = gorsel.shape  # gorsel.shape'ten dönen (satır/yükseklik, sütun/genişlik, kanal) değerlerini ayrı değişkenlere aktarır.

print("Gorselin Boyutları", gorsel.shape)   # Görüntünün (yükseklik, genişlik, kanal) boyut bilgisini ekrana yazdırır.
print("Gorselin Yuksekliği", yukseklik)     # Görüntünün dikey piksel sayısını (satır sayısı) yazdırır.
print("Gorselin Genisliği", genislik)       # Görüntünün yatay piksel sayısını (sütun sayısı) yazdırır.
print("Gorselin Kanal", kanal)              # Görüntüdeki renk kanalı sayısını (renkli BGR görüntüde genelde 3) yazdırır.

cv2.imshow("1. Gorsel", gorsel)             # 'gorsel' matrisini "1. Gorsel" başlıklı bir pencerede ekranda gösterir.
cv2.waitKey(0)                              # Klavyeden bir tuşa basılana kadar (0 = sonsuz) programın beklemesini sağlar.
cv2.destroyAllWindows()                     # Açık tüm OpenCV pencerelerini kapatır ve bellek kaynaklarını temizler.