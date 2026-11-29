import cv2          # OpenCV kütüphanesini içe aktarır (görüntü okuma, çizim, kamera yakalama, yeniden boyutlandırma ve pencere işlemleri için).
import numpy as np    # NumPy kütüphanesini 'np' takma adıyla içe aktarır (görüntü ve video karelerini sayısal matris olarak temsil etmek için).


def resim_alma():   # Bir görüntüyü yükleyen (veya yoksa yapay test görüntüsü üreten) ve boyut bilgilerini gösteren fonksiyon tanımı.
    YOL = "resim/renk.gif"        # Yüklenecek görüntü dosyasının yolunu değişkene atar.
    gorsel = cv2.imread(YOL)    # Belirtilen yoldaki dosyayı okur ve NumPy dizisi olarak döndürür (dosya yoksa veya açılamazsa None döner).

    if gorsel is None:          # Görüntü dosyası okunamadıysa alternatif yapay görüntü oluşturma bloğuna girer.
        print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın")  # Kullanıcıya dosyanın okunamadığını bildiren uyarı mesajı basar.
        gorsel = np.zeros((300, 400, 3), dtype=np.uint8)  # 300 satır (yükseklik), 400 sütun (genişlik), 3 kanal (BGR) ve 0-255 tam sayı (uint8) tipinde siyah bir matris oluşturur.
        cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1) # (50,50)'den (350,250)'ye BGR=(0,165,255) (turuncu) renkte içi dolu (-1) dikdörtgen çizer.
        cv2.circle(gorsel, (200, 150), 60, (0, 255, 0)) # Merkezi (200,150) ve yarıçapı 60 olan çember çizer. (Not: BGR'de (0,255,0) yeşildir; kalınlık belirtilmediği için 1 piksel kenarlı çizilir.)

    # Resmin Künyesini elde etme (Görüntünün matris boyutlarını ve kanal sayısını alma bölümü)
    yukseklik, genislik, kanal = gorsel.shape  # gorsel.shape'ten gelen (yükseklik/satır, genişlik/sütun, kanal) değerlerini ayrı değişkenlere aktarır.

    print("Gorselin Boyutları", gorsel.shape)   # Görüntünün (yükseklik, genişlik, kanal) boyut bilgisini ekrana yazdırır.
    print("Gorselin Yuksekliği", yukseklik)     # Görüntünün dikey piksel sayısını yazdırır.
    print("Gorselin Genisliği", genislik)       # Görüntünün yatay piksel sayısını yazdırır.
    print("Gorselin Kanal", kanal)              # Görüntüdeki renk kanalı sayısını (renkli BGR görüntüde genelde 3) yazdırır.

    cv2.imshow("1. Gorsel", gorsel)             # Oluşturulan veya okunan 'gorsel' matrisini "1. Gorsel" başlıklı pencerede gösterir.
    cv2.waitKey(0)                              # Klavyeden herhangi bir tuşa basılana kadar (0 = sonsuz) pencerenin açık kalmasını sağlar.
    cv2.destroyAllWindows()                     # Açık tüm OpenCV pencerelerini kapatır ve bellek kaynaklarını serbest bırakır.

def kamera_alma():  # Bilgisayara bağlı kameradan canlı görüntü alıp işleyen ve ekranda gösteren fonksiyon tanımı.
    print("Kamera Fonksiyonu Çalışmaya Başladı..")  # Kamera fonksiyonunun başladığını belirten bilgi mesajı yazdırır.
    kamera = cv2.VideoCapture(0)                # Varsayılan (0 numaralı) kamerayı/webcami başlatmak için VideoCapture nesnesi oluşturur.
    if not kamera.isOpened():                   # Kamera bağlantısı açılamadıysa (kamera yoksa, izin verilmediyse veya başka uygulama kullanıyorsa) çalışır.
        print("Kamera Çalışmadı")               # Kullanıcıya kameranın açılamadığını bildirir.
        return                                  # Fonksiyondan erken çıkarak aşağıdaki döngünün çalışmasını engeller.

    while True:                                 # Kamera kapatılana veya 'q' tuşuna basılana kadar canlı kareleri sürekli okumak için sonsuz döngü başlatır.
        ok, kare = kamera.read()                # Kameradan tek bir kare okur; 'ok' (boolean) okuma başarısını, 'kare' ise görüntü matrisini tutar.
        if not ok:                              # Kare okunamazsa (örneğin kamera bağlantısı koparsa) döngüden çıkar.
            break                               # while döngüsünü sonlandırır.
        kare = cv2.resize(kare, (400,300))      # Gelen kamera karesini genişlik 400, yükseklik 300 piksel olacak şekilde yeniden boyutlandırır.
        kare = cv2.flip(kare, 1)                # Kareyi yatay eksende (1 -> sağ-sol) aynalar; ayna görüntüsü hissi verir.
        cv2.imshow("Kamera Çalışıyor", kare)    # İşlenmiş 'kare' görüntüsünü "Kamera Çalışıyor" başlıklı pencerede gösterir.

        if cv2.waitKey(1) & 0xFF == ord("q"):   # 1 ms bekler; basılan tuşun 8 bitlik değerini (0xFF maskesiyle) alıp 'q' karakteriyle karşılaştırır.
            break                               # 'q' tuşuna basıldıysa döngüden çıkıp kamerayı kapatma aşamasına geçer.
    kamera.release()                            # Kamera donanımını serbest bırakır (diğer uygulamaların kamerayı kullanabilmesi için önemlidir).
    cv2.destroyAllWindows()                     # Açık olan tüm OpenCV pencerelerini kapatır.

if __name__ == "__main__":                      # Betik doğrudan çalıştırıldığında (başka bir dosyadan import edilmediğinde) aşağıdaki bloğu çalıştırır.
    print("Görüntü İşleme Workshop --> Resim Video Kamera Uygulaması")  # Uygulama başlığını konsola yazdırır.
    resim_alma()                                # Görüntü yükleme ve gösterme fonksiyonunu çağırır.
    kamera_alma()                               # Canlı kamera yakalama ve gösterme fonksiyonunu çağırır.