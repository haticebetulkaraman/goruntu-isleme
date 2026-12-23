# Görüntü İşleme Uygulamaları (OpenCV & NumPy)

Bu depo, **Python**, **OpenCV (`cv2`)** ve **NumPy** kullanarak temel görüntü işleme kavramlarını öğrenmek ve uygulamak amacıyla hazırlanan `d01`–`d05` betiklerini içerir.

## Ders ve Uygulama İçerikleri

* **`d01.py` – Dijital Görüntünün Anatomisi:** Görüntünün bilgisayarda sayısal bir matris olarak temsil edilmesi; boyut (`shape`), kanal sayısı, piksel değerleri ve veri tipi (`dtype`) incelemesi. `cv2.imread()` fonksiyonunun renkleri varsayılan olarak **BGR** sırasıyla okuduğunun vurgulanması.
* **`d02.py` – Temel Görüntü İşlemleri:** Görüntüler üzerinde temel manipülasyon ve işleme adımları (renk/kanal işlemleri, boyutlandırma, kırpma veya temel piksel/matris uygulamaları).
* **`d02_2.py` – Ek Görüntü İşleme Uygulaması:** `d02.py` kapsamındaki kavramları pekiştiren ek alıştırma ve deneme betiği.
* **`d03.py` – Renk Dönüşümleri ve Eşikleme:** Renk uzayı dönüşümleri (örneğin gri tonlama), yoğunluk/parlaklık ayarları ve eşikleme (thresholding) uygulamaları.
* **`d04.py` – Filtreleme ve Kenar İncelemesi:** Bulanıklaştırma/gürültü giderme filtreleri, çekirdek (kernel) tabanlı işlemler ve görüntüdeki geçiş/kenar bilgilerinin incelenmesi.
* **`d05.py` – Geometrik İşlemler ve Uygulama:** Boyutlandırma, kırpma/döndürme veya çizim işlemleri ile temel görüntü işleme adımlarının bir arada uygulanması.
*  **`d06.py`** – **Histogram Çizimi ve Pozlama Teşhisi:** `cv2.calcHist` ve normalize edilmiş tuval üzerinde gri seviye histogramı oluşturur; ortalama ve standart sapma değerlerine göre karanlık, parlak, düşük kontrastlı veya iyi pozlanmış görüntü teşhisi koyarak dört örnek paneli yan yana görüntüler.
*   **`d07.py` – Kontrast Germe, Histogram Eşitleme ve CLAHE:** Düzgün ve dengesiz ışıklı senaryolarda kontrast germe, `equalizeHist` ve `CLAHE` yöntemlerini histogramlarıyla kıyaslar; renkli görüntülerde BGR eşitlemenin renk bozduğunu, LAB uzayında `CLAHE` uygulamanın ise detayları koruduğunu gösterir.
*   **`d08.py` – Canlı Histogram ve Kontrast Modları:** Kamera veya yedek videodan aldığı karelerde orijinal, germe, eşitleme ve CLAHE modları arasında geçiş yaparak canlı histogram, teşhis ve kontrast metriklerini yan yana gösterir.
*   **`d09.py` – Gürültü Türleri ve Filtre Yarışması:** Gaussian ve tuz-biber gürültüsü ekleyip ortalama, Gauss ve medyan filtrelerinin performansını PSNR metrikleriyle karşılaştırır ve sonuç panellerini gösterir.
*   **`d10.py` – Canlı Gürültü Temizleme ve Fark Analizi:** Kamera veya yedek videoda ortalama, Gauss, medyan ve bilateral filtreleri çekirdek boyutuyla birlikte uygular; FPS, Laplacian keskinlik ve silinen detay fark haritasını yan yana gösterir.
* **`d11.py` – Sobel Türevleri ve Canny Eşik Analizi:** Gauss bulanıklaştırmanın gürültü kenarlarını azalttığını gösterir; Sobel X/Y yönlü türevleri ve farklı Canny eşik çiftlerinin piksel sayılarını karşılaştırır.
* **`d12.py` – Canlı Adaptif Eşikleme Karşılaştırması:** Kamera veya yedek videoda sabit eşik, Otsu ve adaptif (Gaussian/Mean) eşiklemeyi gerçek zamanlı kıyaslar; eşik, blok boyutu ve `C` parametrelerinin klavyeyle ayarlanmasına imkân tanır.
* **`d13.py` – Morfolojik İşlemler ve Maske Temizleme:** Aşınma, genişleme, açma ve kapama işlemlerinin ikili maskedeki parça ve delik sayılarına etkisini ölçer; açma + kapama reçetesini altı panelli karşılaştırmayla gösterir.
* **`d14.py` – Canlı HSV Renk Maskesi ve Morfoloji:** Trackbar'larla veya ekran ortasından renk öğrenerek HSV maskesi oluşturur; açma-kapama morfolojisinin parça/delik sayısına etkisini ve maskelenmiş sonucu dörtlü panelde gösterir.
* **`d15.py` – Kontur Analizi, Bounding Box ve Merkez Tespiti:** Eşikleme ve morfoloji sonrası dış konturları bulur; alan filtresiyle gürültüyü eleyip bounding box, en/boy oranı ve moment tabanlı merkez koordinatlarını çizerek maske ile yan yana gösterir.
* **`d16.py` – Merkez Tabanlı Nesne Takibi ve Çizgi Sayacı:** Hareketli sahne veya videodaki nesneleri merkez mesafesine göre ID ile takip eder, yörünge izlerini çizer ve sanal çizgiyi aşağı/yukarı geçenleri sayar.
* **`d17.py` – CustomTkinter ROI ve Nesne Sayım Arayüzü:** Video veya kamera akışında eşik tabanlı kontur tespiti yapar; fareyle yeşil/kırmızı ROI şeritleri çizme, parlaklık/kontrast/FPS takibi, ekran görüntüsü alma ve video kaydı özelliklerini sunar.
* **`d18.py` – KVKK Yüz ve Plaka Maskeleme:** Haar Cascade ile yüz, kenar ve oran analiziyle plaka adaylarını tespit eder; bulanıklaştırma, pikselleştirme ve düz kapatma yöntemlerini kamera, resim veya yapay sahnede uygular.
* **`d19.py` – Su Üstü Hedef Tespiti:** LAB/CLAHE aydınlatma dengeleme ve HSV su rengi öğrenme ile renk maskesi, MOG2 hareket maskesi ve ikisinin kesişimini birleştirerek ufuk çizgisi altında hedef tespiti yapar.
* **`d20.py` – Otonom Karar Destek Sistemi:** Su üstü hedef tespiti ve merkez takibini yönlendirme komutları, tahmini mesafe/hız kalibrasyonu, yasak bölge ihlal alarmı, HUD çizimi ve `ciktilar/telemetri.json` kaydıyla birleştirir.
* **`d21.py` – YOLOv8 ile Canlı Nesne Tespiti ve Analiz:** `ultralytics` YOLOv8 modeliyle kamera, video veya görsellerde trafik odaklı tespit yapar; güven eşiği deneyleri, model hız/FPS kıyaslaması ve sınıf filtreleme sunar.
* **`d22.py` – YOLOv8 + ByteTrack Yol Güvenliği Analizi:** Araçları kimlik ve yörünge izleriyle takip eder; sol/sağ şerit poligonlarında anlık ve toplam sayım, yoğunluk etiketi, kare atlama/FPS kontrolü ve `ciktilar/trafik_analizi.json` raporu üretir.
