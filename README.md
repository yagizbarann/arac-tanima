# 🚘 Araç Tanıma Uygulaması

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-arayüz-red)
![OpenCV](https://img.shields.io/badge/OpenCV-görüntü%20işleme-green)
![YOLO](https://img.shields.io/badge/YOLO-nesne%20tespiti-orange)
![CLIP](https://img.shields.io/badge/CLIP-tahmin-purple)

Görüntü İşleme dersi projesi. Kullanıcı bir araç fotoğrafı yükler veya kamerayla çeker; uygulama aracı bulur, markasını ve modelini tahmin eder, plakasını gizler ve ikinci el araştırması için bilgi sunar.

![Giriş sayfası](giris.png)

## 📑 İçindekiler
- [Nasıl çalışır?](#-nasıl-çalışır)
- [Özellikler](#-özellikler)
- [Kullanılan yöntemler](#-kullanılan-yöntemler)
- [Kurulum](#-kurulum)
- [Proje yapısı](#-proje-yapısı)
- [Sınırlılıklar](#-sınırlılıklar)

## ⚙️ Nasıl çalışır?

```mermaid
flowchart LR
    A[Fotoğraf yükle] --> B[YOLO: araç tespiti]
    B --> C[YOLO: plaka bulma ve gizleme]
    C --> D[Araç kırpılır]
    D --> E[CLIP: marka-model tahmini]
    D --> F[HSV ve K-Means: renk analizi]
    E --> G[Kasa ve ilan bağlantıları]
    E --> H[Isı haritası]
```

## ✨ Özellikler

### 1. Araç tespiti ve marka-model tahmini
YOLO fotoğraftaki aracı bulup kutuya alır ve kırpar. CLIP, kırpılan araç ile model listesini karşılaştırır, en olası üç tahmini yüzdeleriyle gösterir. Güven düşükse kullanıcıyı uyarır.

![Araç tespiti](tespit.png)

### 2. Klasik görüntü işleme adımları
OpenCV ile gri tonlama, Gaussian bulanıklaştırma, histogram eşitleme ve Canny kenar tespiti uygulanır. Canny eşikleri arayüzden ayarlanabilir.

![Görüntü işleme adımları](islemler.png)

### 3. Plaka gizleme (gizlilik)
Plaka için eğitilmiş bir YOLO modeli plakayı bulur, alana Gaussian bulanıklaştırma uygulanır. Bulunamazsa alan elle seçilebilir.

![Plaka gizleme](plaka.png)

### 4. Dayanıklılık laboratuvarı
Fotoğraf bilerek karartılır, bulanıklaştırılır ve gürültü eklenir. Ardından medyan filtre ve CLAHE ile düzeltilir. Tahminin bozulması ve toparlanması yan yana görülür.

![Dayanıklılık laboratuvarı](laboratuvar.png)

### 5. Yapay zekâ nereye bakıyor? (Isı haritası)
Fotoğrafın bölgeleri sırayla gri yamayla kapatılır ve tahmin olasılığındaki düşüş ölçülür (occlusion sensitivity). Düşüş ne kadar büyükse o bölge karar için o kadar önemlidir, kırmızı ile gösterilir.

![Isı haritası](isi.png)

### 6. Renk paleti
K-Means kümeleme ile aracın baskın renkleri bulunur, renk adı ve yüzdesiyle gösterilir.

![Renk paleti](palet.png)

### 7. İki araç karşılaştırma
İki araç yüklenir, model ve kasa seçilir. Tablo, yıllık yakıt masrafı ve basit bir puanlama ile öneri sunulur. Sahibinden ve arabam.com için yıl aralığı ve fiyat sınırı içeren arama bağlantıları oluşturulur.

![Karşılaştırma 1](karsilastirma1.png)

![Karşılaştırma 2](karsilastirma2.png)

## 🧰 Kullanılan yöntemler

| Konu | Yöntem / Kütüphane |
|---|---|
| Arayüz | Streamlit |
| Temel görüntü işleme | OpenCV: gri tonlama, Gaussian, histogram eşitleme, Canny, CLAHE |
| Araç ve plaka tespiti | YOLO (Ultralytics) |
| Marka-model tahmini | CLIP (Hugging Face Transformers) |
| Renk analizi | HSV renk uzayı, K-Means (scikit-learn) |
| Açıklanabilirlik | Occlusion sensitivity ısı haritası |

## 🚀 Kurulum

```
git clone https://github.com/yagizbarann/arac-tanima.git
cd arac-tanima
pip install -r requirements.txt
streamlit run app.py
```

İlk çalıştırmada YOLO ve CLIP modelleri otomatik indirilir, internet gerekir.

## 📁 Proje yapısı

```
app.py           ana uygulama ve sayfa düzeni
tanima.py        CLIP ile tahmin, HSV renk tahmini
plaka.py         plaka bulma ve bulanıklaştırma
kasa.py          kasa bilgileri ve ilan bağlantıları
karsilastir.py   iki araç karşılaştırma ve öneri
deney.py         dayanıklılık laboratuvarı
isi.py           ısı haritası
renk.py          K-Means renk paleti
tema.py          tasarım
arkaplan.jpg     arka plan fotoğrafı
.streamlit/      tema ayarları (config.toml)
```

## ⚠️ Sınırlılıklar
- Model yalnızca tanımlı araç listesindeki modelleri tanır.
- Model yılı fotoğraftan tahmin edilmez, kasa kullanıcı tarafından seçilir.
- Teknik bilgiler, tüketim ve konfor değerleri yaklaşıktır.
- Fiyatlar otomatik çekilmez, ilan sitelerine arama bağlantısı verilir.
- Öneri, yapay zekâ değil basit bir ağırlıklı puanlama formülüdür.

## 🙏 Kaynaklar
- YOLO: Ultralytics
- Plaka modeli: morsetechlab/yolov11-license-plate-detection (Hugging Face)
- CLIP: openai/clip-vit-base-patch32
- Arka plan fotoğrafı: Unsplash, Alexis AMZ DA CRUZ