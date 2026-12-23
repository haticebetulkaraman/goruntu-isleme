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
