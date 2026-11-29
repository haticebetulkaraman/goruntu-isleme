import os  # Klasör oluşturma gibi işletim sistemi işlemleri için os modülünü içe aktarır.

import cv2  # Görüntü/video okuma, çizim, matris aritmetiği ve pencere işlemleri için OpenCV'yi içe aktarır.
import numpy as np  # Çok boyutlu sayısal diziler ve matris işlemleri için NumPy'ı içe aktarır.

a = np.uint8([[250]])  # 0-255 aralığında (uint8) 250 değerini içeren 1x1 NumPy dizisi oluşturur.
b = np.uint8([[20]])  # 0-255 aralığında (uint8) 20 değerini içeren 1x1 NumPy dizisi oluşturur.

print("=" * 55)  # Konsolda ayırıcı olarak 55 tane '=' karakteri yazdırır.
print(" ARİTMETİK TUZAĞI")  # Bölüm başlığını konsola yazdırır.
print("=" * 55)  # Bölüm başlığının altına ayırıcı çizgi basar.
print("  NumPy   : 250 + 20 = " + str(int((a + b)[0][0])).rjust(3)  # NumPy '+' işlemi 8 bitte 256'ya göre taşma (wrap-around) yaparak 14 üretir.
      + "   <- TAŞTI, başa döndü!")  # NumPy'deki taşma davranışını açıklayan metni ekler.
print("  cv2.add : 250 + 20 = " + str(int(cv2.add(a, b)[0][0])).rjust(3)  # OpenCV cv2.add işlemi doyma (saturation) yaparak 255'in üzerine çıkmaz.
      + "   <- DOYDU, 255'te kaldı")  # OpenCV'deki doyma davranışını açıklayan metni ekler.
print("\n  Kural: Görüntü aritmetiğinde cv2.add / cv2.subtract kullanın.\n")  # Görüntü işlemlerinde taşma yerine doyma kullanılması kuralını yazar.


def filigran_uret(genislik, yukseklik):  # Belirtilen genişlik ve yükseklikte filigran katmanı üreten fonksiyonu tanımlar.
    kat = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)  # (yükseklik, genişlik, 3 kanal) boyutunda siyah (0) uint8 matris oluşturur.
    cv2.rectangle(kat, (0, yukseklik - 46), (genislik, yukseklik),  # Ekranın en altında 46 piksellik yatay dikdörtgen alan tanımlar.
                  (40, 20, 10), -1)  # Alt dikdörtgeni BGR=(40, 20, 10) rengiyle içi dolu (-1) olarak çizer.
    cv2.putText(kat, "IYC Tech Workshop  |  Bilgisayarli Goru",  # Alt şeritte yer alacak workshop başlığı metnini belirler.
                (12, yukseklik - 16), cv2.FONT_HERSHEY_SIMPLEX,  # Metnin sol alt koordinatını ve yazı tipini ayarlar.
                0.6, (255, 220, 120), 2)  # Yazı ölçeğini 0.6, BGR rengini (255, 220, 120) ve kalınlığını 2 yapar.
    cv2.putText(kat, "Ali Cetinkaya", (genislik - 230, 34),  # Sağ üst kısma isim metnini yerleştirir.
                (12, yukseklik - 16) if False else cv2.FONT_HERSHEY_SIMPLEX,  # Sans-serif yazı tipini kullanır.
                0.7, (120, 220, 255), 2)  # Yazı ölçeğini 0.7, BGR rengini (120, 220, 255) ve kalınlığını 2 yapar.
    cv2.line(kat, (genislik - 232, 44), (genislik - 40, 44),  # Sağ üstteki ismin altına çizilecek yatay çizginin uç noktalarını belirler.
             (120, 220, 255), 2)  # Çizgiyi (120, 220, 255) BGR rengi ve 2 piksel kalınlıkla çizer.
    return kat  # Oluşturulan filigran matrisini döndürür.


def canli_filigran(kaynak=0):  # Kamera veya video kaynağından canlı kare alıp filigran ve parlaklık uygulayan fonksiyonu tanımlar.
    kap = cv2.VideoCapture(kaynak)  # Verilen kaynaktan (0: varsayılan kamera veya video yolu) video yakalama nesnesi açar.
    if not kap.isOpened():  # Kaynak açılamadıysa yedek video dosyasına geçmek için koşula girer.
        print("[!] Kamera açılamadı. Video dosyası deneniyor...")  # Kamera açılamadığı bilgisini yazar.
        kap = cv2.VideoCapture("veri/video/ornek.mp4")  # Alternatif video dosyasını açmayı dener.
        if not kap.isOpened():  # Yedek video dosyası da açılamadıysa fonksiyondan çıkar.
            print("[!] Görüntü kaynağı bulunamadı.")  # Kaynak bulunamadığını bildirir.
            return  # Fonksiyonu sonlandırır.

    ok, kare = kap.read()  # Boyutları belirlemek için kaynaktan ilk kareyi okur.
    if not ok:  # İlk kare okunamadıysa hata verip fonksiyondan çıkar.
        print("[!] Kare okunamadı.")  # Kare okuma hatası mesajını yazdırır.
        return  # Fonksiyonu sonlandırır.

    kare = cv2.resize(kare, (640, 480))  # İlk kareyi 640x480 boyutuna yeniden boyutlandırır.
    h, w = kare.shape[:2]  # Karenin yükseklik (h) ve genişlik (w) değerlerini alır.
    filigran = filigran_uret(w, h)  # Kare boyutuna uygun filigran matrisini üretir.

    saydamlik = 0.65  # Filigranın karıştırma ağırlığı için başlangıç değerini ayarlar.
    parlaklik = 0  # Kare parlaklık değişimi için başlangıç değerini 0 yapar.

    print("""
    ------------------------------------------------------
     KONTROLLER
       + / -   : filigran saydamlığı
       w / s   : parlaklık artır / azalt  (cv2.add)
       k       : kareyi 'ciktilar/' klasörüne kaydet
       q       : çık
    ------------------------------------------------------
    """)  # Kullanıcının canlı pencere açıkken kullanabileceği klavye kısayollarını yazdırır.

    sayac = 0  # Kaydedilen kare dosyalarını numaralandırmak için sayaç başlatır.
    while True:  # Kullanıcı çıkış yapana kadar video/kamera karelerini işleyen döngüyü başlatır.
        ok, kare = kap.read()  # Kaynaktan sıradaki kareyi okur; okuma durumunu 'ok', görüntüyü 'kare' değişkenine atar.
        if not ok:  # Kare okunamadıysa (örneğin video bittiyse) başa sarmak için bloğa girer.
            kap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Video oynatma konumunu ilk kareye (0) sıfırlar.
            continue  # Döngünün bir sonraki adımına geçer.

        kare = cv2.resize(kare, (w, h))  # Kareyi çalışma boyutuna (640x480) getirir.
        if kaynak == 0:  # Kaynak canlı kamera (0) ise görüntüyü aynalamak için koşula girer.
            kare = cv2.flip(kare, 1)  # Kareyi yatay eksende (1) çevirerek ayna görüntüsü oluşturur.

        if parlaklik != 0:  # Parlaklık değeri sıfırdan farklıysa parlaklık ayarlama bloğuna girer.
            sabit = np.full(kare.shape, abs(parlaklik), dtype=np.uint8)  # Kareyle aynı boyutta mutlak parlaklık değerinden oluşan uint8 matris oluşturur.
            kare = cv2.add(kare, sabit) if parlaklik > 0 \
                else cv2.subtract(kare, sabit)  # Parlaklık pozitifse cv2.add ile parlaklığı artırır, negatifse cv2.subtract ile azaltır.

        sonuc = cv2.addWeighted(kare, 1.0, filigran, saydamlik, 0)  # 'kare' ve 'filigran' görüntülerini belirtilen ağırlıklarla birleştirir.

        cv2.putText(sonuc, "saydamlik=" + format(saydamlik, ".2f")  # Güncel saydamlık değerini iki ondalık basamaklı metne çevirir;
                    + "  parlaklik=" + format(parlaklik, "+d"),  # güncel parlaklık değerini işaretli tam sayı olarak metne ekler.
                    (12, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)  # Durum bilgisini sol üste sarı (0, 255, 255) renkle yazar.

        cv2.imshow("2. Ders - Canli Filigran", sonuc)  # İşlenmiş son kareyi başlıkla birlikte ekranda gösterir.

        tus = cv2.waitKey(1) & 0xFF  # 1 ms klavye girişi bekler ve basılan tuşun 8 bitlik değerini alır.
        if tus == ord("q"):  # 'q' tuşuna basıldıysa döngüden çıkmak için koşula girer.
            break  # Ana while döngüsünü sonlandırır.
        elif tus in (ord("+"), ord("=")):  # '+' veya '=' tuşuna basıldıysa saydamlığı artırmak için koşula girer.
            saydamlik = min(1.0, saydamlik + 0.05)  # Saydamlığı 0.05 artırır ve üst sınırı 1.0 ile sınırlar.
        elif tus == ord("-"):  # '-' tuşuna basıldıysa saydamlığı azaltmak için koşula girer.
            saydamlik = max(0.0, saydamlik - 0.05)  # Saydamlığı 0.05 azaltır ve alt sınırı 0.0 ile sınırlar.
        elif tus == ord("w"):  # 'w' tuşuna basıldıysa parlaklığı artırmak için koşula girer.
            parlaklik = min(100, parlaklik + 5)  # Parlaklığı 5 artırır ve üst sınırı 100 ile sınırlar.
        elif tus == ord("s"):  # 's' tuşuna basıldıysa parlaklığı azaltmak için koşula girer.
            parlaklik = max(-100, parlaklik - 5)  # Parlaklığı 5 azaltır ve alt sınırı -100 ile sınırlar.
        elif tus == ord("k"):  # 'k' tuşuna basıldıysa o anki kareyi kaydetmek için koşula girer.
            os.makedirs("ciktilar", exist_ok=True)  # "ciktilar" klasörü yoksa oluşturur; varsa hata vermez.
            ad = "ciktilar/filigranli_" + str(sayac).zfill(3) + ".jpg"  # Üç basamaklı sıfır dolgulu dosya adını oluşturur.
            cv2.imwrite(ad, sonuc)  # 'sonuc' görüntüsünü belirlenen yola dosya olarak kaydeder.
            print("  [✓] Kaydedildi: " + ad)  # Kayıt işleminin tamamlandığını konsola yazdırır.
            sayac += 1  # Bir sonraki kayıt için sayacı 1 artırır.

    kap.release()  # Video/kamera kaynağını serbest bırakır.
    cv2.destroyAllWindows()  # Açık tüm OpenCV pencerelerini kapatır.


if __name__ == "__main__":  # Betik doğrudan çalıştırıldığında ana bloğu çalıştırır.
    canli_filigran(0)  # Varsayılan kamera (0) ile canli_filigran fonksiyonunu çağırır.