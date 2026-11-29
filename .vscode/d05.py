import os  # Dosya boyutu okuma ve klasör oluşturma gibi işletim sistemi işlemleri için os modülünü içe aktarır.

import cv2  # Video/kamera yakalama, renk uzayı dönüşümü, bulanıklaştırma, kenar bulma, çizim ve video kaydetme için OpenCV'yi içe aktarır.
import numpy as np  # Çok boyutlu matris/dizi işlemleri için NumPy'ı içe aktarır.


def islem_uygula(kare):  # Gelen tek bir video/kamera karesine kenar tespiti ve yeşil kenar bindirmesi uygulayan fonksiyonu tanımlar.
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)  # BGR renkli kareyi tek kanallı gri tonlamalı görüntüye dönüştürür.
    gri = cv2.GaussianBlur(gri, (5, 5), 0)  # Gürültüyü azaltıp kenar tespitini daha kararlı hale getirmek için 5x5 Gauss bulanıklaştırması uygular.
    kenar = cv2.Canny(gri, 80, 160)  # Alt eşik 80 ve üst eşik 160 değerleriyle Canny kenar algılama işlemini uygular.

    renkli_kenar = np.zeros_like(kare)  # 'kare' ile aynı boyut ve veri tipinde, tamamı 0 (siyah) olan bir matris oluşturur.
    renkli_kenar[:, :, 1] = kenar  # Bulunan kenar piksel değerlerini BGR'de 1. indeks olan Yeşil (G) kanalına yerleştirir.

    return cv2.addWeighted(kare, 0.85, renkli_kenar, 0.9, 0)  # Orijinal kareyi (0.85 ağırlık) ve yeşil kenar katmanını (0.9 ağırlık) 'gamma=0' ile harmanlar.


def kaydet(kaynak=0, sure_sn=10, cikti="ciktilar/islenmis_video.mp4"):  # Belirtilen kaynaktan belirli süre boyunca işlenmiş video kaydeden fonksiyonu tanımlar.
    kap = cv2.VideoCapture(kaynak)  # Verilen kaynaktan (0: varsayılan kamera veya video yolu) video yakalama nesnesi açar.
    if not kap.isOpened():  # Kaynak açılamadıysa yedek video dosyasına geçmek için koşula girer.
        print("[!] Kaynak açılamadı, video dosyası deneniyor...")  # Kamera/kaynak açılamadığını konsola yazdırır.
        kap = cv2.VideoCapture("veri/video/ornek.mp4")  # Alternatif video dosyasını açmayı dener.
        if not kap.isOpened():  # Yedek video dosyası da açılamadıysa fonksiyondan çıkar.
            print("[!] Hiçbir görüntü kaynağı bulunamadı.")  # Hiçbir kaynağın açılamadığını bildirir.
            return  # Fonksiyonu erken sonlandırır.

    genislik = int(kap.get(cv2.CAP_PROP_FRAME_WIDTH))  # Kaynaktan gelen karelerin genişliğini piksel cinsinden tam sayı olarak alır.
    yukseklik = int(kap.get(cv2.CAP_PROP_FRAME_HEIGHT))  # Kaynaktan gelen karelerin yüksekliğini piksel cinsinden tam sayı olarak alır.
    fps = kap.get(cv2.CAP_PROP_FPS)  # Kaynağın saniyedeki kare sayısını (FPS) okur.
    if not fps or fps <= 1:  # FPS değeri okunamazsa veya 1'den küçük/eşitse (özellikle bazı webkameralarda 0 dönebilir) yedek değer atar.
        fps = 20.0  # Varsayılan kayıt hızını 20.0 FPS olarak belirler.

    os.makedirs(os.path.dirname(cikti), exist_ok=True)  # Çıktı dosyasının bulunacağı klasör yoksa oluşturur; varsa hata vermez.

    kodek = cv2.VideoWriter_fourcc(*"mp4v")  # MP4 video sıkıştırması için 'mp4v' FourCC kodek kodunu oluşturur.
    yazici = cv2.VideoWriter(cikti, kodek, fps, (genislik, yukseklik))  # İşlenmiş kareleri diske yazacak VideoWriter nesnesini başlatır.

    if not yazici.isOpened():  # Video yazıcı açılamadıysa (kodek veya dosya uzantısı uyumsuzsa) uyarı verip çıkar.
        print("[!] Yazıcı açılamadı. 'XVID' + .avi deneyin.")  # Alternatif kodek ve uzantı önerisinde bulunur.
        kap.release()  # Açık olan video/kamera yakalama kaynağını serbest bırakır.
        return  # Fonksiyondan çıkar.

    hedef_kare = int(fps * sure_sn)  # Belirtilen süre ve FPS değerine göre kaydedilecek toplam hedef kare sayısını hesaplar.
    print("\n    ------------------------------------------------------\n"  # Kayıt başlangıcı bilgi kutusunun üst çizgisini yazar;
          + "     KAYIT BAŞLIYOR\n"  # başlık satırını ekler;
          + "       Çözünürlük : " + str(genislik) + " x " + str(yukseklik) + "\n"  # çözünürlük bilgisini ekler;
          + "       FPS        : " + format(fps, ".1f") + "\n"  # FPS bilgisini 1 ondalık basamakla ekler;
          + "       Süre       : ~" + str(sure_sn) + " sn  ("  # hedef süreyi ekler;
          + str(hedef_kare) + " kare)\n"  # hedef kare sayısını ekler;
          + "       Dosya      : " + cikti + "\n"  # çıktı dosya yolunu ekler;
          + "       'q' ile erken bitirebilirsiniz.\n"  # erken çıkış tuşunu belirtir;
          + "    ------------------------------------------------------\n")  # bilgi kutusunun alt çizgisini kapatır.

    sayac = 0  # Kaydedilen kare sayısını tutmak için sayaç başlatır.
    while sayac < hedef_kare:  # Hedef kare sayısına ulaşılana kadar kare okuyup işleyen döngüyü başlatır.
        ok, kare = kap.read()  # Kaynaktan sıradaki kareyi okur; başarı durumunu 'ok', görüntüyü 'kare' değişkenine atar.
        if not ok:  # Kare okunamazsa (örneğin video dosyası biterse veya kamera koparsa) döngüden çıkar.
            break  # while döngüsünü sonlandırır.

        islenmis = islem_uygula(kare)  # Okunan kareye kenar tespiti ve yeşil kenar bindirme işlemini uygular.

        cv2.circle(islenmis, (genislik - 34, 30), 10, (0, 0, 255), -1)  # Sağ üst köşeye kayıt göstergesi olarak kırmızı (BGR=(0,0,255)) içi dolu çember çizer.
        cv2.putText(islenmis, "REC", (genislik - 100, 38),  # Çemberin soluna "REC" kayıt yazısını yerleştirir.
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)  # Yazı ölçeğini 0.7, rengini kırmızı (0,0,255) ve kalınlığını 2 yapar.

        yazici.write(islenmis)  # İşlenmiş ve kayıt göstergesi eklenmiş kareyi çıktı video dosyasına yazar.
        sayac += 1  # Kaydedilen kare sayacını 1 artırır.

        oran = sayac / hedef_kare  # İlerleme oranını 0.0 ile 1.0 arasında hesaplar.
        dolu = int(oran * 30)  # 30 karakterlik ilerleme çubuğunda kaç karakterin '#' ile dolacağını belirler.
        print("\r  [" + "#" * dolu + "." * (30 - dolu) + "] "  # Aynı satırın başına dönüp (\r) metin tabanlı ilerleme çubuğunu günceller;
              + format(oran * 100, "5.1f") + "%",  # yüzde değerini 5 genişlik ve 1 ondalık basamakla yazdırır;
              end="", flush=True)  # satır sonuna geçmeden (\r ile üzerine yazmak için) çıktıyı anında konsola basar.

        cv2.imshow("Kayit ediliyor... ('q' ile bitir)", islenmis)  # Kaydedilen işlenmiş kareyi canlı önizleme penceresinde gösterir.
        if cv2.waitKey(1) & 0xFF == ord("q"):  # 1 ms bekler ve 'q' tuşuna basılıp basılmadığını kontrol eder.
            break  # 'q' tuşuna basıldıysa kaydı erken bitirip döngüden çıkar.

    kap.release()  # Video veya kamera yakalama kaynağını serbest bırakır.
    yazici.release()  # Video yazıcıyı kapatıp sonlandırarak dosyanın düzgün kaydedilmesini sağlar.
    cv2.destroyAllWindows()  # Açık olan tüm OpenCV pencerelerini kapatır.

    boyut_mb = os.path.getsize(cikti) / (1024 * 1024)  # Oluşan çıktı video dosyasının boyutunu bayttan megabayta (MB) çevirir.
    print("\n\n  [✓] Tamamlandı: " + cikti + "  ("  # Kaydın tamamlandığını ve dosya yolunu yazdırır;
          + format(boyut_mb, ".2f") + " MB, " + str(sayac) + " kare)")  # dosya boyutunu (MB) ve kaydedilen toplam kare sayısını ekler.


if __name__ == "__main__":  # Betik doğrudan çalıştırıldığında ana akışı başlatır.
    kaydet(kaynak=0, sure_sn=10)  # Varsayılan kamera (0) ile 10 saniyelik video kaydetme işlemini çalıştırır.