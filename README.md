# 🚘 Araç Tanıma Uygulaması

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-arayüz-red)
![OpenCV](https://img.shields.io/badge/OpenCV-görüntü%20işleme-green)
![YOLO](https://img.shields.io/badge/YOLO-nesne%20tespiti-orange)
![CLIP](https://img.shields.io/badge/CLIP-tahmin-purple)

Görüntü İşleme dersi projesi. Kullanıcı bir araç fotoğrafı yükler veya kamerayla çeker; uygulama aracı bulur, markasını, modelini ve kasasını tahmin eder, plakasını gizler ve ikinci el araştırması için bilgi sunar. İki aracı yakıt masrafı ve puanlamayla karşılaştırabilir.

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
    D --> E[CLIP: marka ve model tahmini]
    D --> F[HSV ve K-Means: renk analizi]
    E --> G[Gövde tipi ve kasa tahmini]
    G --> H[İlan bağlantıları]
    E --> I[Isı haritası]
    E --> J[Karşılaştırma ve yolculuk hesabı]
```

## ✨ Özellikler

### 1. Araç tespiti ve marka-model tahmini
YOLO fotoğraftaki aracı bulup kutuya alır ve kırpar. CLIP, kırpılan aracı 70 araçlık listeyle karşılaştırır. Önce marka seçilir, sonra o markanın modelleri arasından karar verilir. Gövde tipi (sedan, hatchback, SUV) de tahmin edilip benzer modellerin ayrılmasına yardım eder. Güven düşükse kullanıcı uyarılır, model elle düzeltilebilir. Yüklenen fotoğraflar ekranda standart boyutlu bir kutuya oturtulur.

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

### 7. Kasa tahmini ve ilan bağlantıları
Model tahmin edildikten sonra CLIP, o modelin kasalarından (nesillerinden) hangisine benzediğini tahmin eder. Kullanıcı kasayı listeden değiştirebilir. Seçilen kasanın model yılı aralığı, motor ve güç bilgisi gösterilir. 70 aracın hepsi için kasa bilgisi tanımlıdır.

İlan siteleri için bağlantılar üretilir: Sahibinden bağlantısı otomobil kategorisinde seçilen modeli ve model yılı aralığını arar. Arabam.com için model ve yıl aralığıyla arama bağlantısı oluşturulur.

### 8. İki araç karşılaştırma, yakıt ve elektrik hesabı
İki araç yüklenir, model ve kasa seçilir. Tablo, model yılı, motor ve güç bilgisini yan yana gösterir. Fiyat, yıllık masraf, konfor ve model yılı üzerinden basit bir puanlamayla hangi aracın daha avantajlı olduğu söylenir.

**Yıllık masraf** yakıt türüne göre hesaplanır:

| Yakıt | Birim fiyat | Tüketim birimi |
|---|---|---|
| Benzin | TL/L (Burdur, 11 Aralık 2026 fiyatı) | L / 100 km |
| Dizel | TL/L | L / 100 km |
| Elektrik | TL/kWh (ev şarjı, varsayılan 3,24) | kWh / 100 km |

Formül: `masraf = yıllık km / 100 × tüketim × birim fiyat`. Fiyatlar ve tüketim değerleri kutulardan değiştirilebilir.

**Yolculuk hesaplayıcı:** Girilen mesafe (km) için harcanan yakıt ya da enerji ve toplam maliyet hesaplanır. Elektrikli araçlarda (Tesla Model 3, Y, S, X ve Togg T10X) ek olarak batarya kapasitesine göre tam şarjla menzil (`menzil = batarya / tüketim × 100`) ve mesafe için gereken şarj sayısı gösterilir. Menzil teorik değerdir, kışın ve yüksek hızda düşer.

Elektrikli araç için yıllık masraf (kWh fiyatıyla):

![Elektrikli araç masrafı](elektrik.png)

Yolculuk hesaplayıcı, menzil ve şarj sayısı:

![Yolculuk hesaplayıcı](yolculuk.png)

![Karşılaştırma 1](karsilastirma1.png)

![Karşılaştırma 2](karsilastirma2.png)

### 9. Araç bilgi kartı
Tanınan model için marka ülkesi, sınıf (segment), gövde tipi, üretim yılları, yakıt türleri, kasa sayısı ve Türkiye'de üretilip üretilmediği bilgisi gösterilir. Bilgilerin bir kısmı kasa verisinden hesaplanır, bir kısmı yaklaşıktır.

### 10. Referans fotoğrafla eşleştirme (isteğe bağlı)
CLIP'in tanımadığı yeni modeller için `referans/Model_Adi/` klasörüne örnek fotoğraflar konabilir. Yüklenen fotoğraf bu referanslarla karşılaştırılır, benzerlik yeterliyse model buna göre belirlenir. Telif nedeniyle bu klasör depoya dahil edilmemiştir.

## 🧰 Kullanılan yöntemler

| Konu | Yöntem / Kütüphane |
|---|---|
| Arayüz | Streamlit |
| Temel görüntü işleme | OpenCV: gri tonlama, Gaussian, histogram eşitleme, Canny, CLAHE |
| Araç ve plaka tespiti | YOLO (Ultralytics) |
| Marka, model ve kasa tahmini | CLIP (Hugging Face Transformers), gövde tipi ağırlıklandırması |
| Renk analizi | HSV renk uzayı, K-Means (scikit-learn) |
| Açıklanabilirlik | Occlusion sensitivity ısı haritası |
| Yeni modeller için | Referans fotoğraf eşleştirme (CLIP görüntü vektörleri) |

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
tanima.py        CLIP ile model tahmini, gövde tipi, HSV renk tahmini
kasa.py          kasa tahmini ve ilan bağlantıları
kasa_ek.py       diğer araçların kasa bilgileri
plaka.py         plaka bulma ve bulanıklaştırma
karsilastir.py   iki araç karşılaştırma ve öneri
yolculuk.py      yolculuk, yakıt ve menzil hesabı
referans.py      referans fotoğraf eşleştirme
deney.py         dayanıklılık laboratuvarı
isi.py           ısı haritası
renk.py          K-Means renk paleti
tema.py          tasarım
arkaplan.jpg     arka plan fotoğrafı
.streamlit/      tema ayarları (config.toml)
bilgi.py         araç bilgi kartı (marka ülkesi, sınıf, üretim)
```

## ⚠️ Sınırlılıklar
- Model yalnızca tanımlı 70 araçlık listedeki modelleri tanır. Listede olmayan araçlarda en benzeyenini seçer.
- CLIP yeni çıkan modelleri (ör. Togg) iyi tanımaz. Bunun için referans fotoğraf yöntemi eklenmiştir.
- Kasa ve gövde tipi tahmini kabadır, kullanıcı düzeltebilir. Küçük ve net olmayan fotoğraflarda hata artar.
- Teknik bilgiler, tüketim ve konfor değerleri yaklaşıktır. Elektrik fiyatı ev şarjı varsayımıdır, halka açık hızlı şarj istasyonları daha pahalı olabilir. Batarya kapasiteleri yaklaşıktır.
- Fiyatlar otomatik çekilmez, ilan sitelerine arama bağlantısı verilir.
- Öneri, yapay zekâ değil basit bir ağırlıklı puanlama formülüdür.

## 🙏 Kaynaklar
- YOLO: Ultralytics
- Plaka modeli: morsetechlab/yolov11-license-plate-detection (Hugging Face)
- CLIP: openai/clip-vit-large-patch14
- Arka plan fotoğrafı: Unsplash, Alexis AMZ DA CRUZ
