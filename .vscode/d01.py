# Çok satırlı doküman dizisi (docstring): Betiğin amacını ve temel soruyu/cevabı özetler.
"""
============================================================
1. DERS · Uygulama 1 : DİJİTAL GÖRÜNTÜNÜN ANATOMİSİ
------------------------------------------------------------
 SORU: Bilgisayar bir fotoğrafa baktığında ne "görür"?
 CEVAP: Sayılardan oluşan bir matris. Başka hiçbir şey.

 Bu uygulamada bir görüntünün gerçekte ne olduğunu
 elimizle yoklayacağız: boyut, kanal, piksel, veri tipi.
============================================================
"""

import cv2          # OpenCV kütüphanesini içe aktarır (görüntü okuma, çizim, kanal ayırma ve gösterme işlemleri için).
import numpy as np    # NumPy kütüphanesini 'np' takma adıyla içe aktarır (görüntüleri sayısal matris/dizi olarak yönetmek için).

# ----------------------------------------------------------
# 1) Görüntü yükle
#    imread renkleri BGR sırasıyla okur (RGB DEĞİL!).
#    OpenCV'nin en klasik "tuzağı" budur.
# ----------------------------------------------------------
YOL = "resim/renk.gif"        # Yüklenecek görüntü dosyasının yolunu bir sabitte (büyük harfli değişkende) tutar.
gorsel = cv2.imread(YOL)    # Belirtilen yoldaki görüntüyü diskten okuyup NumPy dizisi olarak yükler (bulamazsa None döner).

if gorsel is None:          # Görüntü okunamadıysa (dosya yoksa veya bozuksa) güvenlik bloğuna girer.
    print(f"[!] '{YOL}' okunamadı. Yerine yapay bir test görüntüsü üretiliyor.")  # Kullanıcıya bilgilendirme mesajı basar.
    gorsel = np.zeros((300, 400, 3), dtype=np.uint8)  # 300 satır (yükseklik), 400 sütun (genişlik), 3 kanal ve 0-255 (uint8) tam sayılı siyah bir matris oluşturur.
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)   # (50,50)'den (350,250)'ye BGR=(0,165,255) yani turuncu renkli içi dolu (-1) dikdörtgen çizer.
    cv2.circle(gorsel, (200, 150), 60, (255, 0, 0), -1)              # Merkezi (200,150) ve yarıçapı 60 olan BGR=(255,0,0) yani mavi renkli içi dolu (-1) çember çizer.

# ----------------------------------------------------------
# 2) Matrisin künyesi
# ----------------------------------------------------------
yukseklik, genislik, kanal = gorsel.shape  # gorsel.shape'ten gelen (satır, sütun, kanal) üçlüsünü sırasıyla değişkenlere açar.

print("=" * 55)                          # Görsel ayırıcı olarak 55 tane '=' karakteri yazdırır.
print(" GÖRÜNTÜNÜN KÜNYESİ")             # Bölüm başlığını yazdırır.
print("=" * 55)                          # Alt çizgi ayırıcısı basar.
print(f"  Boyut (shape)   : {gorsel.shape}   ->  (satır, sütun, kanal)")  # Matrisin boyut bilgisini (shape) ekrana yazar.
print(f"  Genişlik        : {genislik} piksel")                          # Görüntünün yatay piksel sayısını (sütun sayısı) yazar.
print(f"  Yükseklik       : {yukseklik} piksel")                         # Görüntünün dikey piksel sayısını (satır sayısı) yazar.
print(f"  Kanal sayısı    : {kanal}   ->  B, G, R")                     # Renk kanalı sayısını ve OpenCV'deki BGR sırasını gösterir.
print(f"  Veri tipi       : {gorsel.dtype}  ->  her piksel 0-255 arası") # Piksel değerlerinin veri tipini (genelde uint8: 8 bit işaretsiz tam sayı) yazar.
print(f"  Toplam piksel   : {gorsel.size:,} sayı "                      # Matristeki toplam eleman (sayı) sayısını binlik ayraçla (:,) yazar.
      f"({genislik} x {yukseklik} x {kanal})")                           # Toplam sayı hesabının çarpım açılımını gösterir.
print(f"  Bellekte        : {gorsel.nbytes / 1024:.1f} KB")              # Matrisin RAM'de kapladığı alanı byte'tan KB'a çevirip 1 ondalık basamakla yazar.

# ----------------------------------------------------------
# 3) TEK BİR PİKSELE bakalım
#    NumPy indeksleme sırası: [satır, sütun] yani [y, x]
#    Dikkat: matematikteki (x, y) sırasının TERSİ!
# ----------------------------------------------------------
y, x = yukseklik // 2, genislik // 2          # Görüntünün tam orta koordinatlarını tam sayı bölmesi (//) ile hesaplar.
b, g, r = gorsel[y, x]                      # [y, x] konumundaki pikselin Mavi (B), Yeşil (G) ve Kırmızı (R) değerlerini ayrı değişkenlere alır.

print("\n" + "=" * 55)                     # Bir satır boşluk bırakıp üst ayırıcı çizgi basar.
print(" ORTADAKİ TEK PİKSEL")              # Bölüm başlığını yazdırır.
print("=" * 55)                             # Alt ayırıcı çizgi basar.
print(f"  Konum           : (x={x}, y={y})")  # Seçilen pikselin (x, y) koordinatını ekrana yazar.
print(f"  Değer           : B={b}  G={g}  R={r}")  # Pikselin BGR kanal değerlerini gösterir.
print(f"  Not             : Bu 3 sayı, ekranda gördüğünüz o rengin TAMAMI.")  # Dijital rengin 3 sayıdan ibaret olduğunu vurgular.

# ----------------------------------------------------------
# 4) Kanalları ayır ve tek tek göster
#    Her kanal aslında bir GRİ görüntüdür; o rengin
#    "ne kadar parlak" olduğunu tutar.
# ----------------------------------------------------------
mavi, yesil, kirmizi = cv2.split(gorsel)     # 3 kanallı BGR görüntüyü tek kanallı 3 ayrı 2B matrise (Mavi, Yeşil, Kırmızı) böler.

print("\n" + "=" * 55)                     # Boşluk bırakıp ayırıcı çizgi basar.
print(" KANAL ORTALAMALARI (görüntüde hangi renk baskın?)")  # Kanal ortalamaları bölüm başlığını yazar.
print("=" * 55)                             # Alt ayırıcı çizgi basar.
print(f"  Mavi   ortalama : {mavi.mean():6.1f}")     # Mavi kanalındaki tüm piksellerin parlaklık ortalamasını hesaplayıp yazdırır.
print(f"  Yeşil  ortalama : {yesil.mean():6.1f}")    # Yeşil kanalındaki tüm piksellerin parlaklık ortalamasını hesaplayıp yazdırır.
print(f"  Kırmızı ortalama: {kirmizi.mean():6.1f}")  # Kırmızı kanalındaki tüm piksellerin parlaklık ortalamasını hesaplayıp yazdırır.

# Kanalları yan yana göstermek için gri görüntüleri 3 kanala çeviriyoruz
def griyi_renklendir(kanal_gorsel, renk_indeksi):      # Tek bir renk kanalını (gri matrisi) kendi renginde 3 kanallı görüntüye çeviren fonksiyon tanımı.
    """Tek kanalı, kendi renginde görünecek şekilde 3 kanala açar."""  # Fonksiyonun ne iş yaptığını açıklayan docstring.
    bos = np.zeros_like(kanal_gorsel)                   # kanal_gorsel ile aynı boyut ve veri tipinde, tamamı 0 (siyah) olan bir matris üretir.
    katmanlar = [bos, bos, bos]                         # Başlangıçta üç kanalı da boş (siyah) matrislerden oluşan bir liste hazırlar.
    katmanlar[renk_indeksi] = kanal_gorsel              # İstenen kanal indeksine (0: Mavi, 1: Yeşil, 2: Kırmızı) gerçek kanal verisini yerleştirir.
    return cv2.merge(katmanlar)                         # 3 tek kanallı matrisi birleştirip tek bir 3 kanallı (BGR) görüntü olarak döndürür.

panel_ust = np.hstack([gorsel, griyi_renklendir(mavi, 0)])               # Orijinal görüntü ile renklendirilmiş Mavi kanalı yatay olarak (yan yana) birleştirir.
panel_alt = np.hstack([griyi_renklendir(yesil, 1), griyi_renklendir(kirmizi, 2)])  # Renklendirilmiş Yeşil ve Kırmızı kanalları yan yana birleştirir.
panel = np.vstack([panel_ust, panel_alt])                                # Üst ve alt satır panellerini dikey olarak (alt alta) birleştirip 2x2 grid oluşturur.

# Etiketler
etiketler = [("ORIJINAL (BGR)", (10, 30)),                              # 1. panel (sol üst) için etiket metni ve (x, y) metin başlangıç koordinatı.
             ("MAVI KANAL", (genislik + 10, 30)),                        # 2. panel (sağ üst) için etiket metni ve yatayda genişlik kadar kaydırılmış koordinatı.
             ("YESIL KANAL", (10, yukseklik + 30)),                      # 3. panel (sol alt) için etiket metni ve dikeyde yükseklik kadar kaydırılmış koordinatı.
             ("KIRMIZI KANAL", (genislik + 10, yukseklik + 30))]         # 4. panel (sağ alt) için etiket metni ve hem x hem y kaydırılmış koordinatı.
for metin, konum in etiketler:                                           # Etiket listesindeki her bir (metin, konum) çifti üzerinde döner.
    cv2.putText(panel, metin, konum, cv2.FONT_HERSHEY_SIMPLEX,           # 'panel' üzerine 'metin'i 'konum'da, standart sans-serif yazı tipiyle yazar.
                0.7, (255, 255, 255), 2)                                 # Yazı boyutu 0.7, rengi beyaz (255,255,255) ve kalınlığı 2 piksel olarak ayarlanır.

# ----------------------------------------------------------
# 5) Ekrana bas
# ----------------------------------------------------------
print("\n[i] Pencereyi kapatmak için herhangi bir tuşa basın.")          # Kullanıcıya pencereyi nasıl kapatacağını bildirir.
cv2.imshow("1. Ders - Goruntunun Anatomisi", panel)                     # Oluşturulan 2x2 paneli başlıklı bir OpenCV penceresinde gösterir.
cv2.waitKey(0)                                                           # Klavyeden herhangi bir tuşa basılana kadar (0 = sonsuz bekleme) programın beklemesini sağlar.
cv2.destroyAllWindows()                                                  # Açılan tüm OpenCV pencerelerini kapatır ve ilgili bellek kaynaklarını serbest bırakır.

# ============================================================
#  DENEYİN:
#   1. gorsel[y, x] = [0, 0, 255]  yazıp tek pikseli kırmızı yapın.
#   2. gorsel[100:150, 200:300] = [0, 255, 0] ile bir BÖLGEYİ boyayın.
#      (Bu, bir sonraki dersteki ROI kavramının ta kendisidir.)
#   3. print(gorsel[0:3, 0:3]) ile ham sayıları görün.
# ============================================================