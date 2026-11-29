import cv2          # OpenCV kütüphanesini içe aktarır (görüntü okuma, çizim, bulanıklaştırma, döndürme, yeniden boyutlandırma ve pencere gösterimi için).
import numpy as np    # NumPy kütüphanesini 'np' takma adıyla içe aktarır (görüntüleri sayısal matris/dizi olarak yönetmek için).


def test_gorseli():  # Dosya bulunamadığında kullanılacak yapay test görüntüsünü oluşturan fonksiyon tanımı.
    g = np.full((360, 480, 3), 25, dtype=np.uint8)  # 360 satır (yükseklik), 480 sütun (genişlik), 3 kanal (BGR) ve 0-255 tam sayı (uint8) tipinde, tüm pikselleri 25 (koyu gri) olan bir matris oluşturur.
    for i in range(0, 480, 40):                    # x ekseninde 0'dan 480'e kadar 40'ar piksellik aralıklarla döngü kurar.
        cv2.line(g, (i, 0), (i, 360), (60, 60, 60), 1)  # (i, 0)'dan (i, 360)'a BGR=(60,60,60) renk ve 1 piksel kalınlıkla dikey ızgara çizgisi çizer.
    for i in range(0, 360, 40):                    # y ekseninde 0'dan 360'a kadar 40'ar piksellik aralıklarla döngü kurar.
        cv2.line(g, (0, i), (480, i), (60, 60, 60), 1)  # (0, i)'den (480, i)'ye BGR=(60,60,60) renk ve 1 piksel kalınlıkla yatay ızgara çizgisi çizer.
    cv2.rectangle(g, (140, 100), (340, 260), (0, 140, 255), -1)  # (140,100)'den (340,260)'ye BGR=(0,140,255) (turuncu) renkte içi dolu (-1) dikdörtgen çizer.
    cv2.circle(g, (240, 180), 55, (230, 60, 60), -1)  # Merkezi (240,180), yarıçapı 55 olan BGR=(230,60,60) (mavi tonlu) içi dolu (-1) çember çizer.
    cv2.putText(g, "ROI", (196, 192), cv2.FONT_HERSHEY_SIMPLEX,  # 'g' üzerine "ROI" yazısını (196, 192) konumundan başlayarak sans-serif fontla yazar.
                1.1, (255, 255, 255), 3)            # Yazı ölçeğini 1.1, rengini beyaz (255,255,255) ve kalınlığını 3 piksel olarak ayarlar.
    return g                                        # Hazırlanan yapay test görüntüsünü döndürür.


gorsel = cv2.imread("veri/resim/ornek.jpg")         # Belirtilen dosya yolundan görüntüyü okur ve NumPy dizisi olarak yükler (bulamazsa None döner).
if gorsel is None:                                  # Görüntü okunamadıysa alternatif test görüntüsünü yükler.
    gorsel = test_gorseli()                         # test_gorseli() fonksiyonunu çağırıp 'gorsel' değişkenine atar.
gorsel = cv2.resize(gorsel, (480, 360))             # Görüntüyü genişlik 480, yükseklik 360 piksel olacak şekilde yeniden boyutlandırır.
h, w = gorsel.shape[:2]                             # gorsel.shape'in ilk iki elemanını (yükseklik 'h' ve genişlik 'w') alır.

x1, y1, x2, y2 = 120, 80, 360, 280                  # İlgi bölgesi (ROI) için sol-üst (x1, y1) ve sağ-alt (x2, y2) koordinat sınırlarını belirler.
roi = gorsel[y1:y2, x1:x2]                          # [satır aralığı, sütun aralığı] yani [y1:y2, x1:x2] dilimleme ile ROI alt matrisini alır.

roi_gosterim = gorsel.copy()                        # Orijinal 'gorsel' matrisinin bağımsız bir kopyasını oluşturur.
cv2.rectangle(roi_gosterim, (x1, y1), (x2, y2), (0, 255, 0), 2)  # Kopya görüntü üzerinde ROI sınırlarını BGR=(0,255,0) (yeşil) renkte 2 piksel kalınlıkla çizer.
cv2.putText(roi_gosterim, "ROI", (x1, y1 - 8),      # ROI kutusunun hemen üstüne (y1 - 8) "ROI" etiketini yazar.
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)  # Yazı boyutu 0.6, rengi yeşil (0,255,0) ve kalınlığı 2 piksel olarak ayarlanır.

print("Orijinal boyut :", gorsel.shape)             # Ana görüntünün (yükseklik, genişlik, kanal) boyutunu ekrana yazar.
print("ROI boyutu     :", roi.shape)                # Kırpılan ROI bölgesinin (yükseklik, genişlik, kanal) boyutunu ekrana yazar.

roi_islenmis = gorsel.copy()                        # Yalnızca ROI bölgesine işlem uygulamak için görüntünün yeni bir kopyasını alır.
roi_islenmis[y1:y2, x1:x2] = cv2.GaussianBlur(     # ROI alanını Gauss bulanıklaştırma ile yumuşatıp aynı [y1:y2, x1:x2] bölgesine geri yazar.
    roi_islenmis[y1:y2, x1:x2], (51, 51), 0)        # Kaynak ROI bölgesi, 51x51 çekirdek (kernel) boyutu ve standart sapma sigmaX=0 (otomatik hesaplanır) parametreleri.

merkez = (w // 2, h // 2)                             # Görüntünün tam orta noktasını (x_merkez, y_merkez) tam sayı bölmesiyle hesaplar.
ACI = 30                                            # Döndürme açısını derece cinsinden (30 derece, pozitif değer saat yönünün tersine) belirler.
OLCEK = 1.0                                         # Döndürme sırasında ölçek faktörünü (1.0 = boyut değişmeden) ayarlar.

M = cv2.getRotationMatrix2D(merkez, ACI, OLCEK)     # Belirtilen merkez, açı ve ölçeğe göre 2x3 afin döndürme matrisini üretir.
dondurulmus = cv2.warpAffine(gorsel, M, (w, h),     # 'M' matrisini kullanarak görüntüyü (w, h) boyutunda yeni bir matrise dönüştürür (döndürür).
                             borderValue=(20, 20, 20))  # Döndürme sonrası dışarıda kalan boş kenarları BGR=(20,20,20) koyu gri ile doldurur.
cv2.putText(dondurulmus, str(ACI) + " derece", (10, 28),  # Döndürülmüş görüntünün sol üstüne (10, 28) "30 derece" bilgisini yazar.
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)  # Yazı boyutu 0.7, rengi sarı (0,255,255) ve kalınlığı 2 piksel olarak ayarlanır.


def dijital_zoom(kare, kat=2.0):                    # Verilen kareye merkezden 'kat' oranında dijital yakınlaştırma uygulayan fonksiyon tanımı.
    yuk, gen = kare.shape[:2]                       # Gelen karenin yükseklik ve genişlik değerlerini alır.
    yeni_g, yeni_y = int(gen / kat), int(yuk / kat) # Yakınlaştırma için kırpılacak merkez pencerenin genişlik ve yüksekliğini hesaplar.
    x0 = (gen - yeni_g) // 2                        # Kırpma penceresinin sol kenarının x koordinatını (merkezleyecek şekilde) bulur.
    y0 = (yuk - yeni_y) // 2                        # Kırpma penceresinin üst kenarının y koordinatını (merkezleyecek şekilde) bulur.
    kirpik = kare[y0:y0 + yeni_y, x0:x0 + yeni_g]    # Hesaplanan merkez penceredeki pikselleri kırparak alt matrisi çıkarır.
    return cv2.resize(kirpik, (gen, yuk), interpolation=cv2.INTER_LINEAR)  # Kırpılan bölgeyi orijinal (gen, yuk) boyutuna çift doğrusal (linear) enterpolasyonla büyütür.


zoomlu = dijital_zoom(gorsel, 2.0)                   # Orijinal görüntüye 2.0x dijital zoom uygular.
cv2.putText(zoomlu, "2x dijital zoom", (10, 28),    # Yakınlaştırılmış görüntünün sol üstüne (10, 28) "2x dijital zoom" metnini yazar.
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)  # Yazı boyutu 0.7, rengi sarı (0,255,255) ve kalınlığı 2 piksel olarak ayarlanır.

ust = np.hstack([roi_gosterim, roi_islenmis])       # Üst satır paneli: ROI işaretli görüntü ile sadece ROI'si bulanıklaştırılmış görüntüyü yan yana birleştirir.
alt = np.hstack([dondurulmus, zoomlu])              # Alt satır paneli: 30 derece döndürülmüş görüntü ile 2x zoomlu görüntüyü yan yana birleştirir.
panel = np.vstack([ust, alt])                       # Üst ve alt satırları dikey olarak birleştirip 2x2 karşılaştırma paneli oluşturur.

for metin, konum in [("1. ROI secimi", (10, h - 12)),  # 4 panel karesi için alt kısım etiket metinlerini ve (x, y) koordinatlarını tanımlayan liste üzerinde döner.
                     ("2. Sadece ROI bulanik", (w + 10, h - 12)),  # Sağ üst kare için yatayda 'w' kadar kaydırılmış etiket konumu.
                     ("3. Dondurme", (10, 2 * h - 12)),  # Sol alt kare için dikeyde '2 * h' tabanına göre konumlandırılmış etiket.
                     ("4. Dijital zoom", (w + 10, 2 * h - 12))]:  # Sağ alt kare için hem x hem y kaydırılmış etiket konumu.
    cv2.putText(panel, metin, konum, cv2.FONT_HERSHEY_SIMPLEX,  # Her bir panel karesinin altına ilgili başlık metnini çizer.
                0.55, (255, 255, 255), 2)           # Yazı boyutu 0.55, rengi beyaz (255,255,255) ve kalınlığı 2 piksel olarak ayarlanır.

cv2.imshow("2. Ders - ROI, Dondurme, Zoom", panel)  # 2x2 birleştirilmiş paneli "2. Ders - ROI, Dondurme, Zoom" başlıklı pencerede ekrana getirir.
print("\n[i] Kapatmak için herhangi bir tuşa basın.")  # Pencereyi kapatma talimatını konsola yazdırır.
cv2.waitKey(0)                                      # Klavyeden herhangi bir tuşa basılana kadar (0 = sonsuz bekleme) pencereyi açık tutar.
cv2.destroyAllWindows()                             # Tüm OpenCV pencerelerini kapatır ve kaynakları serbest bırakır.