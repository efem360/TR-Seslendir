
<!--
╔══════════════════════════════════════════════════════════════════════╗
║                    TÜRKÇE SESLİ OKUYUCU                            ║
║               Professional GitHub Documentation                    ║
╚══════════════════════════════════════════════════════════════════════╝
-->

<div align="center">

# 🔊 Türkçe Sesli Okuyucu

### Çoklu Ses Motorlu • Yerel ve Çevrim İçi • Türkçe Metin Seslendirme Platformu

<p>
  <strong>Python</strong> ·
  <strong>Flask</strong> ·
  <strong>JavaScript</strong> ·
  <strong>Piper TTS</strong> ·
  <strong>Edge TTS</strong>
</p>

<p>
  Windows üzerinde çalışan, farklı ses sentezleme motorlarını
  tek bir arayüzden yönetmeyi amaçlayan Türkçe seslendirme uygulaması.
</p>

<p>
  <img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Language-Turkish-E30A17?style=for-the-badge" alt="Turkish">
</p>

<p>
  <img src="https://img.shields.io/badge/Architecture-64--bit-blue?style=flat-square">
  <img src="https://img.shields.io/badge/Interface-Web%20UI-purple?style=flat-square">
  <img src="https://img.shields.io/badge/Engines-Multi--Engine-success?style=flat-square">
  <img src="https://img.shields.io/badge/Operating%20Mode-Local%20%2B%20Online-orange?style=flat-square">
</p>

</div>

---

# 📖 İçindekiler

- [1. Proje Hakkında](#-1-proje-hakkında)
- [2. Projenin Amacı](#-2-projenin-amacı)
- [3. Temel Özellikler](#-3-temel-özellikler)
- [4. Desteklenen Ses Motorları](#-4-desteklenen-ses-motorları)
- [5. Sistem Mimarisi](#-5-sistem-mimarisi)
- [6. Teknoloji ve Yazılım Altyapısı](#-6-teknoloji-ve-yazılım-altyapısı)
- [7. Sistem Gereksinimleri](#-7-sistem-gereksinimleri)
- [8. Proje Dizin Yapısı](#-8-proje-dizin-yapısı)
- [9. Kurulum](#-9-kurulum)
- [10. Uygulamanın Çalıştırılması](#-10-uygulamanın-çalıştırılması)
- [11. Ses Motorlarının Çalışma Prensibi](#-11-ses-motorlarının-çalışma-prensibi)
- [12. Konuşma Hızı Yönetimi](#-12-konuşma-hızı-yönetimi)
- [13. Türkçe Karakter ve Unicode Desteği](#-13-türkçe-karakter-ve-unicode-desteği)
- [14. Model Yönetimi](#-14-model-yönetimi)
- [15. Depolama ve Dosya Yönetimi](#-15-depolama-ve-dosya-yönetimi)
- [16. Uygulama Arayüzü](#-16-uygulama-arayüzü)
- [17. API ve Backend Yapısı](#-17-api-ve-backend-yapısı)
- [18. Loglama ve Hata Yönetimi](#-18-loglama-ve-hata-yönetimi)
- [19. Performans ve Kaynak Yönetimi](#-19-performans-ve-kaynak-yönetimi)
- [20. Güvenlik ve Gizlilik](#-20-güvenlik-ve-gizlilik)
- [21. Test ve Doğrulama](#-21-test-ve-doğrulama)
- [22. Geliştirme ve Katkıda Bulunma](#-22-geliştirme-ve-katkıda-bulunma)
- [23. Sürüm Geçmişi](#-23-sürüm-geçmişi)
- [24. Yol Haritası](#-24-yol-haritası)
- [25. Bilinen Sınırlamalar](#-25-bilinen-sınırlamalar)
- [26. Lisans ve Üçüncü Taraf Bileşenler](#-26-lisans-ve-üçüncü-taraf-bileşenler)
- [27. Proje Bilgileri](#-27-proje-bilgileri)

---

# 🔊 1. Proje Hakkında

**Türkçe Sesli Okuyucu**, metinlerin farklı yapay ses sentezleme teknolojileri kullanılarak ses dosyalarına dönüştürülmesini sağlayan, Windows odaklı bir masaüstü yardımcı uygulamasıdır.

Uygulama, klasik bir metin okuma yazılımından farklı olarak birden fazla Text-to-Speech (TTS) motorunu ortak bir kullanıcı arayüzünde bir araya getirmeyi hedefler.

Projenin temel yaklaşımı, farklı ses sentezleme teknolojilerinin tek bir uygulama üzerinden seçilebilmesi, yönetilebilmesi ve kullanılabilmesidir.

Sistem hem yerel çalışan ses motorlarını hem de çevrim içi ses hizmetlerini destekleyecek şekilde tasarlanmıştır.

Uygulamanın web tabanlı yerel arayüzü Python ve Flask altyapısıyla çalışır. Kullanıcı, internet tarayıcısı üzerinden uygulamanın yerel adresine bağlanarak metin seslendirme ve model yönetimi işlemlerini gerçekleştirebilir.

## Projenin temel bileşenleri

| Bileşen | Açıklama |
|---|---|
| Kullanıcı arayüzü | HTML, CSS ve JavaScript |
| Uygulama sunucusu | Python / Flask |
| Yerel ses sentezleme | Piper ve diğer yerel motorlar |
| Çevrim içi ses sentezleme | Microsoft Edge TTS |
| Ses oynatma | Pygame |
| Model yönetimi | Yerel model ve dosya yönetimi |
| Çıktı yönetimi | Yerel ses dosyaları |
| Kayıt sistemi | Uygulama log dosyaları |

---

# 🎯 2. Projenin Amacı

Projenin geliştirilmesindeki temel amaç, farklı ses sentezleme sistemlerinin ayrı ayrı kurulması ve yönetilmesi ihtiyacını azaltarak bunları tek bir uygulama içerisinde birleştirmektir.

### Tasarım hedefleri

- Türkçe metinlerin seslendirilmesi.
- Birden fazla ses motorunun desteklenmesi.
- Yerel ve çevrim içi ses sentezlemenin bir arada sunulması.
- Ses modellerinin uygulama içerisinden yönetilebilmesi.
- Kullanıcıya anlaşılır bir arayüz sağlanması.
- Ses dosyalarının yerel olarak saklanması.
- Motorların birbirinden bağımsız çalışabilmesi.
- Gereksiz sistem kaynaklarının tüketilmesinin önlenmesi.
- Türkçe karakterlerin doğru aktarılması ve seslendirilmesi.
- Yeni ses motorlarının ileride sisteme eklenebilmesine uygun bir yapı oluşturulması.

### Tasarım prensipleri

1. **Modülerlik:** Her ses motoru kendi çalışma düzenine sahip olmalıdır.
2. **Bağımsızlık:** Bir motorun hatası diğer motorların kullanımını gereksiz yere etkilememelidir.
3. **Yerel kontrol:** Yerel motorların model dosyaları proje içerisinde yönetilebilmelidir.
4. **Performans:** Gereksiz arka plan işlemlerinden kaçınılmalıdır.
5. **Şeffaflık:** Kurulum, doğrulama ve hata durumları kullanıcıya açıkça gösterilmelidir.
6. **Uyumluluk:** Mevcut özellikler sonraki sürümlerde korunmalıdır.

---

# ✨ 3. Temel Özellikler

## 3.1. Çoklu ses motoru desteği

Farklı TTS teknolojileri tek arayüz üzerinden kullanılabilir.

Desteklenen motorlar:

- Piper
- EMA
- Yazgı
- Microsoft Edge TTS

## 3.2. Yerel ses sentezleme

Yerel motorlar, gerekli modeller bilgisayara kurulduktan sonra internet bağlantısı olmadan çalışabilecek şekilde tasarlanmıştır.

Bu yapı, internet bağlantısına bağımlı kalmadan ses üretimi yapılabilmesini sağlar.

## 3.3. Çevrim içi ses sentezleme

Microsoft Edge TTS üzerinden çevrim içi ses üretimi gerçekleştirilebilir.

Çevrim içi motorun kullanılabilmesi için internet bağlantısı gereklidir.

## 3.4. Model kurulumu

Yerel ses motorlarının gerekli model dosyaları uygulama tarafından yönetilebilir.

## 3.5. Model doğrulama

Kurulu model dosyalarının kullanılabilirliği ayrı bir işlemle kontrol edilebilir.

Kurulum ve doğrulama işlemleri birbirinden farklıdır:

- Kurulum: Model dosyalarının edinilmesi ve yerleştirilmesi.
- Doğrulama: Modelin kullanılabilir olduğunun kontrol edilmesi.

## 3.6. Seslendirme

Kullanıcı metnini seçilen motor ve ses profili üzerinden seslendirebilir.

## 3.7. Ses dosyası yönetimi

Üretilen ses dosyaları proje içerisindeki çıktı dizininde saklanabilir.

## 3.8. Depolama yönetimi

Model ve önbellek dizinlerinin depolama kullanımlarının görüntülenmesi hedeflenir.

## 3.9. Konuşma hızı

Ses motorunun desteklediği ölçüde konuşma hızı ayarlanabilir.

## 3.10. Hata kayıtları

Uygulama sırasında oluşan hataların log dosyasında saklanması amaçlanır.

---

# 🎙️ 4. Desteklenen Ses Motorları

## 4.1. Piper TTS

Piper, yerel olarak çalışan bir Text-to-Speech çözümüdür.

Projedeki Piper ses profilleri:

| Ses profili | Motor | Çalışma şekli |
|---|---|---|
| DFKI | Piper | Yerel |
| Fahrettin | Piper | Yerel |
| Fettah | Piper | Yerel |

### Piper'ın temel özellikleri

- Yerel ses sentezleme.
- Model dosyalarının bilgisayarda saklanması.
- İnternet bağlantısı olmadan çalışma imkânı.
- Komut satırı veya Python entegrasyonu üzerinden çalışabilme.
- Model yapılandırma dosyalarıyla çalışma.

### Model dosyaları

Piper modelleri genellikle model dosyası ve ilgili yapılandırma dosyasından oluşur.

Örnek:

```text
voices/
└── Piper/
    └── DFKI/
        ├── model.onnx
        └── model.onnx.json
```

Gerçek dosya isimleri kullanılan model paketine göre değişebilir.

### Piper için önemli teknik konu

Türkçe karakterlerin doğru aktarılması ile Türkçe telaffuz kalitesi aynı problem değildir.

UTF-8 kodlaması metnin doğru aktarılmasını sağlar. Ancak doğru fonemleştirme ve telaffuz için modelin dil desteği ve eSpeak-NG yapılandırması da uygun olmalıdır.

Bu nedenle Piper testleri hem karakter aktarımını hem de üretilen sesin gerçek telaffuzunu kapsamalıdır.

---

## 4.2. EMA

EMA, projede kullanılan yerel ses motorlarından biridir.

EMA'nın model dosyaları ve varsa model önbellekleri kendi dizininde tutulmalıdır.

Hedeflenen dizin:

```text
voices/
└── EMA/
    ├── Cache/
    └── Model/
```

EMA için önemli konular:

- Model dosyalarının bağımsız saklanması.
- Önbellek dizininin diğer motorlardan ayrılması.
- Model yükleme işlemlerinin kontrol edilmesi.
- Ses üretimi sırasında hata yönetimi.
- Desteklenen hız parametrelerinin doğru uygulanması.

EMA'nın kullandığı kesin model dosyaları, paket adı, model tanımlayıcıları ve API parametreleri ilgili sürümün kaynak kodu ve dokümantasyonuyla belirlenmelidir.

---

## 4.3. Yazgı

Yazgı, projede kullanılan diğer bir yerel ses motorudur.

Hedeflenen dizin:

```text
voices/
└── Yazgi/
    ├── Cache/
    └── Model/
```

Yazgı için önemli teknik hedefler:

- Bağımsız model depolaması.
- Motor bazında önbellek yönetimi.
- Model doğrulama.
- Ses üretimi ve hata yönetimi.
- Konuşma hızı desteğinin incelenmesi.

Yazgı'nın kesin model mimarisi, kullandığı Python paketi ve parametreleri kaynak koduyla doğrulanmalıdır.

---

## 4.4. Microsoft Edge TTS

Microsoft Edge TTS, çevrim içi çalışan ses sentezleme sistemidir.

Projede kullanılan Türkçe ses profilleri:

| Görünen ad | Ses tanımlayıcısı |
|---|---|
| Emel | `tr-TR-EmelNeural` |
| Ahmet | `tr-TR-AhmetNeural` |

### Edge TTS özellikleri

- Çevrim içi ses sentezleme.
- Türkçe ses profilleri.
- Yerel model indirme ihtiyacının bulunmaması.
- Ses hızının desteklenen parametre üzerinden ayarlanabilmesi.

### Önemli

Edge TTS çevrim içi bir hizmettir.

Bu nedenle:

- İnternet bağlantısı gerektirir.
- Yerel Piper modeli gibi çalışmaz.
- Emel ve Ahmet için ayrıca yerel model dosyası saklanması gerekmez.
- Hizmetin kullanılabilirliği dış servis koşullarına bağlıdır.

---

# 🏗️ 5. Sistem Mimarisi

Uygulamanın genel mimarisi aşağıdaki mantığa dayanır:

```mermaid
flowchart TD
    A["Kullanıcı"] --> B["Web Tarayıcısı"]
    B --> C["HTML / CSS / JavaScript"]
    C --> D["Flask Backend"]

    D --> E["Ses Motoru Yönetimi"]

    E --> F["Piper TTS"]
    E --> G["EMA"]
    E --> H["Yazgı"]
    E --> I["Microsoft Edge TTS"]

    F --> J["Yerel Ses Dosyası"]
    G --> J
    H --> J
    I --> J

    J --> K["outputs/"]
    D --> L["logs/app.log"]
    E --> M["voices/"]
```

## 5.1. Frontend

Kullanıcı arayüzü tarayıcı üzerinden çalışır.

Temel sorumlulukları:

- Metin giriş alanı.
- Ses motoru seçimi.
- Ses profili seçimi.
- Konuşma hızı kontrolü.
- Seslendirme işleminin başlatılması.
- Kurulum ve doğrulama işlemlerinin yönetilmesi.
- İşlem durumlarının görüntülenmesi.
- Hata mesajlarının gösterilmesi.

## 5.2. Backend

Backend, Python ve Flask kullanılarak çalışır.

Temel sorumlulukları:

- API isteklerinin karşılanması.
- Ses motorunun belirlenmesi.
- Motorun başlatılması.
- Model dosyalarının kontrol edilmesi.
- Ses üretiminin gerçekleştirilmesi.
- Çıktı dosyalarının yönetilmesi.
- Hata kayıtlarının tutulması.

## 5.3. Ses motoru katmanı

Her motorun kendi çalışma biçimi vardır.

Bu nedenle motorların bütün parametrelerini tek bir ortak komut gibi değerlendirmek doğru değildir.

Örneğin:

- Edge TTS hız değerini kendi hız parametresi üzerinden kullanır.
- Piper kendi desteklediği sentezleme parametrelerini kullanır.
- EMA ve Yazgı kendi API'lerinin desteklediği parametrelerle çalışmalıdır.

## 5.4. Dosya sistemi katmanı

Ses modelleri, önbellekler, çıktı dosyaları ve loglar birbirinden ayrılmalıdır.

Bu yaklaşım model yönetimini kolaylaştırır ve farklı motorların dosyalarının birbirine karışmasını önler.

---

# 💻 6. Teknoloji ve Yazılım Altyapısı

| Teknoloji | Kullanım amacı |
|---|---|
| Python | Ana uygulama dili |
| Flask | Yerel web sunucusu ve API |
| HTML5 | Kullanıcı arayüzü |
| CSS3 | Arayüz tasarımı |
| JavaScript | İstemci tarafı işlemler |
| Edge TTS | Çevrim içi ses sentezleme |
| Piper | Yerel ses sentezleme |
| Pygame | Ses oynatma |
| JSON | Model yapılandırmaları ve veri aktarımı |
| Subprocess | Harici süreç yönetimi gereken işlemler |
| Logging | Hata ve işlem kayıtları |

## 6.1. Python

Python, uygulamanın temel çalışma dilidir.

Proje geliştirme ortamında kullanılan sürüm:

```text
Python 3.12.7
Architecture: 64-bit
```

## 6.2. Flask

Flask, yerel web sunucusunu ve backend API katmanını oluşturur.

Bilinen çalışma sürümü:

```text
Flask 3.1.3
```

## 6.3. Edge TTS

Çevrim içi ses üretiminde kullanılan Python paketi:

```text
edge-tts 7.4.2
```

## 6.4. Pygame

Ses oynatma işlemlerinde kullanılan paket:

```text
pygame 2.6.1
```

## 6.5. Sanal Python ortamı

Projenin Python bağımlılıkları `.venv` dizininde tutulur.

Böylece sistem genelindeki Python paketleriyle proje paketleri birbirinden ayrılır.

---

# 🖥️ 7. Sistem Gereksinimleri

## Minimum yazılım gereksinimleri

| Bileşen | Gereksinim |
|---|---|
| İşletim sistemi | Windows 10 veya üzeri |
| Python | 3.12.x, 64-bit |
| Python paket yöneticisi | pip |
| Web tarayıcısı | Güncel Chromium tabanlı veya uyumlu tarayıcı |
| Depolama | Kullanılan modellere göre değişir |
| İnternet | Paket kurulumu ve Edge TTS için |

## Donanım gereksinimleri

Donanım ihtiyacı seçilen ses motoruna ve modele göre değişir.

Yerel modellerde:

- RAM kullanımı modele göre değişir.
- CPU kullanımı ses üretim süresini etkiler.
- Model dosyaları depolama alanı gerektirir.
- Bazı motorlar ek çalışma zamanı bileşenlerine ihtiyaç duyabilir.

Çevrim içi motorlarda:

- İnternet bağlantısı gerekir.
- Ses sentezleme işlemi yerel model çalıştırma ile aynı kaynak tüketim yapısına sahip değildir.

---

# 📁 8. Proje Dizin Yapısı

Önerilen proje organizasyonu:

```text
Turkce_Sesli_Okuyucu/
│
├── main.py
├── baslat.bat
│
├── requirements.txt
├── requirements-optional.txt
│
├── README.md
├── LICENSE
├── .gitignore
│
├── .venv/
│
├── voices/
│   │
│   ├── Piper/
│   │   ├── DFKI/
│   │   ├── Fahrettin/
│   │   └── Fettah/
│   │
│   ├── EMA/
│   │   └── Cache/
│   │
│   ├── Yazgi/
│   │   └── Cache/
│   │
│   └── Edge/
│       └── README.txt
│
├── outputs/
│   └── .keep
│
└── logs/
    └── app.log
```

**Not:** Bu, v2.3 için hedeflenen mantıksal dizin yapısıdır. Gerçek kaynak kodunda kullanılmayan klasörler veya farklı adlandırmalar bulunabilir.

## 8.1. `main.py`

Ana uygulama dosyasıdır.

Beklenen sorumluluklar:

- Flask uygulamasının başlatılması.
- API uç noktalarının yönetilmesi.
- Ses motorlarının çalıştırılması.
- Seslendirme işlemlerinin gerçekleştirilmesi.
- Model yönetimi.
- Dosya yönetimi.
- Hata kayıtları.

## 8.2. `baslat.bat`

Windows üzerinden uygulamayı başlatmak için kullanılan komut dosyasıdır.

## 8.3. `requirements.txt`

Ana Python bağımlılıklarının listelendiği dosyadır.

## 8.4. `requirements-optional.txt`

İsteğe bağlı motor veya özelliklerin ek bağımlılıklarını barındırmak için kullanılan dosyadır.

## 8.5. `.venv/`

Projeye özel Python sanal ortamıdır.

GitHub deposuna yüklenmemelidir.

## 8.6. `voices/`

Ses modelleri ve motorlara ait yerel verilerin saklandığı ana dizindir.

## 8.7. `outputs/`

Üretilen ses dosyalarının saklandığı dizindir.

## 8.8. `logs/`

Uygulama kayıtlarının tutulduğu dizindir.

---

# ⚙️ 9. Kurulum

## 9.1. Python kurulumu

Öncelikle Windows sisteminde Python 3.12.x 64-bit kurulu olmalıdır.

Python kontrolü:

```bat
python --version
```

Python mimarisini kontrol etmek için:

```bat
python -c "import struct; print(struct.calcsize('P') * 8, 'bit')"
```

Beklenen mimari:

```text
64 bit
```

## 9.2. Proje klasörünün hazırlanması

Proje dosyalarını bilgisayara çıkartın.

Örnek konum:

```text
C:\Users\zZz\Desktop\Turkce_Sesli_Okuyucu
```

## 9.3. Sanal ortam oluşturulması

Proje dizininde:

```bat
python -m venv .venv
```

## 9.4. Sanal ortamın etkinleştirilmesi

```bat
.venv\Scripts\activate
```

## 9.5. pip güncellemesi

```bat
python -m pip install --upgrade pip
```

## 9.6. Ana paketlerin kurulması

```bat
pip install -r requirements.txt
```

## 9.7. İsteğe bağlı paketler

Gerekli olması durumunda:

```bat
pip install -r requirements-optional.txt
```

## 9.8. Paket kontrolü

```bat
python -m pip list
```

Paketlerin gerçekten kurulu olduğunu doğrulamak için:

```bat
python -c "import flask; print('Flask:', flask.__version__)"
```

Edge TTS kontrolü:

```bat
python -c "import edge_tts; print('Edge TTS: OK')"
```

Pygame kontrolü:

```bat
python -c "import pygame; print('Pygame:', pygame.version.ver)"
```

---

# ▶️ 10. Uygulamanın Çalıştırılması

Windows ortamında önerilen başlatma yöntemi:

```text
baslat.bat
```

Uygulama başarıyla başlatıldığında yerel adres:

```text
http://127.0.0.1:8765
```

Tarayıcı üzerinden bu adrese erişilerek kullanıcı arayüzü açılır.

## Yerel sunucu hakkında

`127.0.0.1` adresi bilgisayarın kendi yerel ağ arayüzünü ifade eder.

Bu nedenle uygulama varsayılan olarak yerel bilgisayardan erişilecek şekilde değerlendirilmelidir.

---

# 🧠 11. Ses Motorlarının Çalışma Prensibi

Text-to-Speech (TTS), yazılı metnin konuşma sesine dönüştürülmesini sağlayan teknolojidir.

Genel olarak işlem şu aşamalardan oluşur:

```mermaid
flowchart TD
    A["Metin girişi"] --> B["Metin doğrulama"]
    B --> C["Ses motoru seçimi"]
    C --> D["Ses profili seçimi"]
    D --> E["Motor yapılandırması"]
    E --> F["TTS sentezleme"]
    F --> G["Ses dosyası"]
    G --> H["Çıktı dizinine kaydetme"]
    H --> I["Ses oynatma veya indirme"]
```

## 11.1. Metin doğrulama

Seslendirme öncesinde metnin boş olup olmadığı ve kullanılabilirliği kontrol edilmelidir.

## 11.2. Motor seçimi

Kullanıcı tarafından seçilen ses motoru belirlenir.

## 11.3. Ses profili seçimi

Motorun desteklediği ses profili seçilir.

## 11.4. Sentezleme

Metin, ilgili motorun desteklediği yöntemle ses verisine dönüştürülür.

## 11.5. Çıktı

Oluşturulan ses dosyası uygulamanın çıktı dizinine kaydedilir.

---

# 🎚️ 12. Konuşma Hızı Yönetimi

Konuşma hızı farklı ses motorlarında farklı teknik parametrelerle kontrol edilebilir.

v2.3 için belirlenen kullanıcı arayüzü:

| Özellik | Değer |
|---|---|
| Minimum hız | 0.50× |
| Maksimum hız | 2.00× |
| Artış miktarı | 0.05× |
| Varsayılan hız | 1.00× |
| Kontrol tipi | Slider |

Örnek hız değerleri:

```text
0.50×
0.75×
1.00×
1.25×
1.50×
1.75×
2.00×
```

## Motorlara göre hız yönetimi

### Edge TTS

Edge TTS hız parametresi yüzde bazlı bir değer üzerinden uygulanabilir.

Örnek dönüşüm:

```python
rate = round((speed - 1.0) * 100)
```

Örnek:

```text
0.50×  → -50%
1.00×  → +0%
1.50×  → +50%
2.00×  → +100%
```

### Piper

Piper'ın desteklediği sürüm ve arayüzde `length_scale` parametresi kullanılabilir.

Genel dönüşüm yaklaşımı:

```python
length_scale = 1.0 / speed
```

Bu dönüşüm, ilgili Piper sürümünde parametrenin desteklendiği doğrulandıktan sonra kullanılmalıdır.

### EMA ve Yazgı

Her motorun kendi API dokümantasyonu incelenerek hız desteği uygulanmalıdır.

Bir motorun hız parametresini desteklemediği durumda kullanıcıya gerçek dışı bir hız değişikliği uygulanmış gibi gösterilmemelidir.

---

# 🇹🇷 13. Türkçe Karakter ve Unicode Desteği

Türkçe metinlerin doğru işlenmesi projenin en önemli teknik gereksinimlerinden biridir.

Türkçede kullanılan özel karakterler:

```text
Ç ç
Ğ ğ
İ i
I ı
Ö ö
Ş ş
Ü ü
```

## 13.1. UTF-8

Metin aktarımında UTF-8 kodlamasının kullanılması hedeflenmektedir.

Özellikle Windows ortamında:

- Python standart giriş/çıkış kodlaması.
- Alt süreçlerin ortam değişkenleri.
- Dosya okuma ve yazma kodlamaları.
- HTTP istekleri.
- JSON veri aktarımı.

kontrol edilmelidir.

## 13.2. Piper ve Windows kodlaması

Windows konsol kod sayfası ile Python uygulamasının UTF-8 metin aktarımı birbirinden farklı konulardır.

Konsol kod sayfasını değiştirmek, bütün Python alt süreçlerinin doğru UTF-8 aktarımı yaptığı anlamına gelmez.

Piper için hedeflenen yapı:

```python
import os

env = os.environ.copy()

env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"
```

Alt süreçte metin aktarımı gerektiğinde UTF-8 baytları kullanılmalı ve çıktı açıkça UTF-8 olarak çözülmelidir.

Bu yöntem tek başına fonemleştirme veya telaffuz kalitesini garanti etmez.

## 13.3. Türkçe test metni

Aşağıdaki cümle, karakter ve telaffuz testlerinde kullanılmalıdır:

```text
Çağrı, çiçek, düğün, güzel, ışık, öğretmen, öğrenci,
şarkı, üç küçük çocuk bugün Türkçe konuşuyor.
```

Test iki ayrı aşamadan oluşmalıdır:

1. Türkçe karakterlerin motor tarafından doğru alınması.
2. Üretilen sesin Türkçe telaffuz bakımından dinlenerek doğrulanması.

---

# 📦 14. Model Yönetimi

Model yönetimi, yerel ses motorlarının çalışabilmesi için gerekli dosyaların kontrol edilmesini kapsar.

## Temel işlemler

- Model kurulumu.
- Model doğrulama.
- Model durumlarını yenileme.
- Model dosyalarını görüntüleme.
- Model kaldırma.
- Model depolama alanını kontrol etme.

## Kurulum ve doğrulama arasındaki fark

Kurulum işlemi model dosyalarını edinir ve uygun konuma yerleştirir.

Doğrulama işlemi ise mevcut dosyaların ve model yapılandırmasının kullanılabilirliğini kontrol eder.

Bir modelin dosyalarının bulunması, modelin başarıyla çalıştığını tek başına kanıtlamaz.

## Model doğrulama yaklaşımı

Doğrulama işlemleri mümkün olduğunda:

1. Model dosyalarını kontrol etmelidir.
2. Yapılandırma dosyalarını kontrol etmelidir.
3. Gerekli bağımlılıkları kontrol etmelidir.
4. Motorun başlatılabildiğini doğrulamalıdır.
5. Uygunsa örnek ses üretimi gerçekleştirmelidir.

---

# 💾 15. Depolama ve Dosya Yönetimi

Proje içerisindeki dosyaların motor bazında ayrılması hedeflenmektedir.

## Hedeflenen depolama düzeni

```text
voices/
│
├── Piper/
│   ├── DFKI/
│   ├── Fahrettin/
│   └── Fettah/
│
├── EMA/
│   └── Cache/
│
├── Yazgi/
│   └── Cache/
│
└── Edge/
```

## Neden ayrı klasörler?

Motorların ayrı dizinlere sahip olması:

- Model dosyalarının bulunmasını kolaylaştırır.
- Önbelleklerin birbirine karışmasını engeller.
- Depolama kullanımının hesaplanmasını kolaylaştırır.
- Model kaldırma işlemlerini daha kontrollü hâle getirir.
- Yedekleme ve taşıma işlemlerini kolaylaştırır.

## Eski önbelleklerin korunması

Önceki sürümlerde ortak `voices/Cache` dizini kullanılmışsa bu dizindeki dosyalar doğrudan silinmemelidir.

Geçiş sırasında eski verilerin korunması ve yeni motor dizinlerinin kontrollü oluşturulması gerekir.

## Python paketleri ile ses modellerinin farkı

Python bağımlılıkları:

```text
.venv/Lib/site-packages/
```

Ses modelleri:

```text
voices/
```

Python paketleri ses modeli değildir. Bu nedenle ikisinin depolama düzeni birbirinden ayrılmalıdır.

---

# 🎨 16. Uygulama Arayüzü

Arayüzün temel amacı farklı ses motorlarının tek noktadan kullanılmasını sağlamaktır.

## 16.1. Arayüz bileşenleri

- Metin giriş alanı.
- Ses motoru seçimi.
- Ses profili seçimi.
- Konuşma hızı ayarı.
- Seslendirme butonu.
- Model kurulum butonu.
- Model doğrulama butonu.
- Model kaldırma işlemi.
- Durum yenileme işlemi.
- Depolama bilgisi.
- İşlem durumu ve hata mesajları.

## 16.2. Buton renk standardı

v2.3 için belirlenen renk sistemi:

| İşlem | Renk | Kullanım |
|---|---|---|
| Seslendir | Mavi | Ses üretimi |
| İndir / Kur | Yeşil | Kurulum ve edinme |
| Doğrula | Turkuaz | Kontrol işlemleri |
| Sil / Kaldır | Kırmızı | Silme ve kaldırma |
| Durumları yenile | Gri | Yenileme |
| Klasörü aç | Mor | Dosya sistemi işlemleri |

Bu standart, kullanıcıların işlemleri görsel olarak birbirinden ayırmasını kolaylaştırır.

## 16.3. Kullanılabilirlik ilkeleri

- Gereksiz görsel karmaşadan kaçınılmalıdır.
- İşlem butonları anlaşılır olmalıdır.
- Hatalar kullanıcıya açık şekilde gösterilmelidir.
- Uzun süren işlemler sırasında durum bilgisi verilmelidir.
- Gerçek ilerleme bilgisi bulunmuyorsa sahte yüzde gösterilmemelidir.
- Arayüz düşük kaynak tüketimi gözetilerek hazırlanmalıdır.

---

# 🔌 17. API ve Backend Yapısı

Flask, frontend ile ses motorları arasındaki iletişimi sağlar.

Bilinen API uç noktaları:

| Endpoint | İşlev |
|---|---|
| `/api/speak` | Metin seslendirme |
| `/api/install/<id>` | Model kurulumu |
| `/api/verify` | Model doğrulama |

## 17.1. `/api/speak`

Metnin seçilen ses motoru üzerinden seslendirilmesini sağlayan API uç noktasıdır.

Beklenen iş akışı:

```mermaid
sequenceDiagram
    participant U as Kullanıcı
    participant F as Frontend
    participant B as Flask
    participant T as TTS Motoru
    participant O as Output

    U->>F: Metin ve ses seçimi
    F->>B: Seslendirme isteği
    B->>B: Girdi doğrulama
    B->>T: Sentezleme isteği
    T->>B: Ses verisi
    B->>O: Dosyayı kaydet
    B->>F: İşlem sonucu
    F->>U: Sonuç gösterimi
```

## 17.2. `/api/install/<id>`

Belirlenen model veya ses profilinin kurulum işlemini başlatmak için kullanılır.

## 17.3. `/api/verify`

Kurulu modelin doğrulama işlemini gerçekleştirir.

## API geliştirme standartları

API uç noktalarında aşağıdaki konulara dikkat edilmelidir:

- Geçersiz girdilerin reddedilmesi.
- Eksik parametrelerin kontrol edilmesi.
- Hata durumlarının uygun HTTP yanıtlarıyla bildirilmesi.
- Dosya yollarının güvenli biçimde kontrol edilmesi.
- Uzun işlemlerin kullanıcı arayüzünü kilitlememesi.
- İşlem sonuçlarının anlaşılır biçimde döndürülmesi.

**Not:** API isteklerinin kesin JSON alanları ve yanıt şemaları mevcut kaynak koduyla doğrulanmadan burada sabit bir sözleşme olarak tanımlanmamıştır.

---

# 📝 18. Loglama ve Hata Yönetimi

Uygulamanın log dosyası:

```text
logs/app.log
```

Loglama, uygulama sırasında meydana gelen sorunların tespit edilmesi için önemlidir.

## Kaydedilmesi gereken hata türleri

- Ses motorunun başlatılamaması.
- Model dosyasının bulunamaması.
- Model doğrulama hataları.
- Ses sentezleme hataları.
- Dosya yazma hataları.
- Geçersiz API istekleri.
- Bağımlılık eksiklikleri.
- Alt süreç hataları.

## Loglama ilkeleri

- Gerçek hatalar kaydedilmelidir.
- Hata mesajları anlamlı olmalıdır.
- Tekrarlayan gereksiz sorgular log dosyasını şişirmemelidir.
- Hassas bilgiler loglara yazılmamalıdır.
- Beklenmeyen hatalar sessizce yutulmamalıdır.

## Örnek log formatı

```text
2026-12-02 10:00:00 INFO  Application started
2026-12-02 10:00:05 INFO  TTS engine selected
2026-12-02 10:00:10 INFO  Speech generation started
2026-12-02 10:00:12 INFO  Audio output created
2026-12-02 10:00:15 ERROR Speech generation failed
```

Yukarıdaki satırlar örnek log biçimidir; gerçek uygulama çıktısı değildir.

---

# ⚡ 19. Performans ve Kaynak Yönetimi

Uygulama geliştirilirken gereksiz CPU, RAM ve disk kullanımından kaçınılması hedeflenmektedir.

## Performans hedefleri

### Gereksiz sorguların azaltılması

Frontend'in sürekli ve gereksiz API sorgusu göndermesi engellenmelidir.

### Model yükleme yönetimi

Model yükleme işlemleri gereksiz yere tekrar edilmemelidir.

### Konsol çıktıları

Sürekli tekrarlanan durum mesajları ve gereksiz ilerleme çıktıları azaltılmalıdır.

### Flask erişim kayıtları

Sık tekrarlanan polling istekleri konsolu gereksiz yere doldurmamalıdır.

### Arka plan işlemleri

Uzun süren kurulum ve ses üretimi işlemlerinin yönetimi kontrollü olmalıdır.

### Bellek kullanımı

Gereksiz model kopyaları ve kullanılmayan büyük veri nesneleri bellekte tutulmamalıdır.

## Performans yaklaşımı

```text
Daha az gereksiz işlem
        +
Kontrollü model yükleme
        +
Optimize edilmiş sorgular
        +
Sade kullanıcı arayüzü
        =
Daha verimli çalışma
```

---

# 🔐 20. Güvenlik ve Gizlilik

Uygulama yerel bilgisayarda çalışacak şekilde tasarlanmıştır.

Bununla birlikte yerel uygulamalarda da güvenlik ilkelerine dikkat edilmelidir.

## 20.1. Yerel erişim

Uygulama varsayılan olarak:

```text
127.0.0.1:8765
```

üzerinden çalışmalıdır.

Gerekli olmadığı sürece tüm ağ arayüzlerine açık biçimde başlatılmamalıdır.

## 20.2. Dosya sistemi güvenliği

Kullanıcı tarafından verilen dosya yolları kontrol edilmelidir.

Uygulamanın proje dışındaki rastgele dosyaları silmesine izin verilmemelidir.

## 20.3. Hassas bilgiler

API anahtarları, kişisel veriler ve özel erişim bilgileri GitHub deposuna eklenmemelidir.

## 20.4. GitHub güvenliği

Aşağıdaki dizinler ve dosyalar genellikle depoya yüklenmemelidir:

- `.venv/`
- `__pycache__/`
- Geçici ses dosyaları.
- Büyük model dosyaları.
- Kişisel log kayıtları.
- Kullanıcıya ait özel yapılandırmalar.

---

# 🧪 21. Test ve Doğrulama

Bir ses motorunun başarılı şekilde kurulması, ses üretiminin de başarılı olduğu anlamına gelmez.

Bu nedenle testler farklı aşamalara ayrılmalıdır.

## 21.1. Python ortam testi

```bat
python --version
python -m pip list
```

## 21.2. Bağımlılık testi

```bat
python -c "import flask, edge_tts, pygame; print('Dependencies OK')"
```

## 21.3. Edge TTS testi

Örnek test:

```python
import asyncio
import edge_tts

async def main():
    text = "Türkçe ses testi."
    voice = "tr-TR-EmelNeural"

    communicate = edge_tts.Communicate(
        text,
        voice
    )

    await communicate.save("test.mp3")

asyncio.run(main())
```

Bu test Edge TTS üzerinden örnek ses dosyası oluşturmayı kontrol eder.

## 21.4. Türkçe karakter testi

```text
Çağrı, çiçek, düğün, güzel, ışık,
öğretmen, öğrenci, şarkı, üç küçük çocuk
bugün Türkçe konuşuyor.
```

## 21.5. Model doğrulama testi

Her yerel model için:

- Model dosyası kontrolü.
- JSON yapılandırma kontrolü.
- Gerekli bağımlılık kontrolü.
- Motor başlatma kontrolü.
- Örnek ses üretimi.

gerçekleştirilmelidir.

## 21.6. Arayüz testi

- Ses seçimi.
- Motor seçimi.
- Hız kontrolü.
- Seslendirme.
- Model kurulumu.
- Model doğrulama.
- Model kaldırma.
- Hata gösterimi.

## 21.7. ZIP bütünlük testi

Dağıtım öncesinde ZIP dosyası açılabilirlik ve dosya bütünlüğü açısından kontrol edilmelidir.

---

# 👨‍💻 22. Geliştirme ve Katkıda Bulunma

Projeye katkıda bulunmak isteyen geliştiricilerin aşağıdaki yaklaşımı izlemesi önerilir.

1. Projeyi yerel bilgisayara alın.
2. Python sanal ortamını oluşturun.
3. Gerekli bağımlılıkları kurun.
4. İlgili ses motorunu ayrı olarak test edin.
5. Değişiklikleri küçük ve kontrollü tutun.
6. Mevcut özellikleri regresyon testlerinden geçirin.
7. Yeni özelliklerin kurulum ve kullanım bilgilerini dokümante edin.

## Kod kalitesi

- Anlaşılır değişken isimleri kullanılmalıdır.
- Gereksiz kod tekrarından kaçınılmalıdır.
- Hata yönetimi açık olmalıdır.
- Dosya işlemlerinde güvenli yollar kullanılmalıdır.
- Motorlara özel parametreler birbirine karıştırılmamalıdır.
- Türkçe karakter desteği korunmalıdır.

---

# 📌 23. Sürüm Geçmişi

## v1

Projenin ilk sürümü.

## v2

Uygulamanın geliştirilmiş sürümü.

## v2.1

Önceki sürüme göre yapılan geliştirmeleri içeren ara sürüm.

## v2.2

Mevcut çalışma temeli olarak kullanılan sürüm.

Önceki geliştirmeler kapsamında:

- Flask uygulama yapısı.
- Ses motoru yönetimi.
- Model kurulum ve doğrulama işlemleri.
- Depolama raporu.
- Hata kayıtları.
- Arka plan işlem yönetimi.
- Konsol çıktılarının azaltılması.

gibi alanlar ele alınmıştır.

## v2.3 — Planlanan sürüm

v2.3 için belirlenen geliştirmeler:

1. Ses motorlarına özel klasör yapısı.
2. Piper UTF-8 ve Türkçe telaffuz sorunlarının ele alınması.
3. Buton renklerinin standartlaştırılması.
4. Konuşma hızının slider ile kontrol edilmesi.
5. Performans ve konsol düzenlemeleri.
6. Hata kayıtlarının iyileştirilmesi.
7. Mevcut özelliklerin korunması.

**v2.3, bu maddelerin uygulanıp doğrulanması tamamlanmadan yayımlanmış sürüm olarak değerlendirilmemelidir.**

---

# 🛣️ 24. Yol Haritası

## Öncelikli geliştirmeler

- [ ] Motorlara özel model klasörlerinin oluşturulması.
- [ ] EMA önbelleğinin ayrılması.
- [ ] Yazgı önbelleğinin ayrılması.
- [ ] Piper UTF-8 aktarımının iyileştirilmesi.
- [ ] Türkçe fonemleştirme yapılandırmasının incelenmesi.
- [ ] Gerçek Türkçe ses testlerinin gerçekleştirilmesi.
- [ ] Buton renklerinin standartlaştırılması.
- [ ] Konuşma hızı slider'ının eklenmesi.
- [ ] Motor bazında hız desteğinin kontrol edilmesi.
- [ ] Performans iyileştirmeleri.
- [ ] Hata kayıtlarının iyileştirilmesi.
- [ ] Geriye dönük uyumluluk testleri.

## İleriye dönük geliştirmeler

- [ ] Daha fazla Türkçe ses profili.
- [ ] Yeni TTS motorları için modüler entegrasyon.
- [ ] Daha ayrıntılı depolama raporu.
- [ ] Gelişmiş model yönetimi.
- [ ] Ses dosyası formatı seçenekleri.
- [ ] Ses geçmişi yönetimi.
- [ ] Gelişmiş ses önizleme.
- [ ] Daha kapsamlı otomatik test altyapısı.
- [ ] Motor bazında performans raporu.

Bu maddeler geliştirme önerileridir; mevcut sürümde tamamlandıkları anlamına gelmez.

---

# ⚠️ 25. Bilinen Sınırlamalar

## Yerel model gereksinimi

Piper, EMA ve Yazgı gibi yerel motorlar kendi modellerine ve gerekli bağımlılıklarına ihtiyaç duyabilir.

## İnternet gereksinimi

Microsoft Edge TTS çevrim içi çalışır.

## Türkçe telaffuz

UTF-8 karakter aktarımının doğru olması, her ses modelinin Türkçe telaffuzu kusursuz gerçekleştireceği anlamına gelmez.

## Motorlar arası hız farklılıkları

Her ses motorunun hız parametresi ve çalışma yöntemi farklı olabilir.

## Donanım gereksinimi

Yerel ses sentezleme performansı kullanılan modelin büyüklüğüne ve bilgisayar donanımına bağlıdır.

## Model lisansları

Kullanılan ses modellerinin lisansları, dağıtım koşulları ve kullanım hakları ayrıca incelenmelidir.

---

# ⚖️ 26. Lisans ve Üçüncü Taraf Bileşenler

Bu proje farklı açık kaynak ve üçüncü taraf yazılım bileşenlerinden yararlanabilir.

Örnek bileşenler:

- Python
- Flask
- Piper
- Edge TTS
- Pygame
- EMA
- Yazgı

Her bileşenin lisansı ve kullanım koşulları kendi resmî kaynaklarından kontrol edilmelidir.

Ses modellerinin lisansları, onları çalıştıran Python paketlerinin lisanslarından farklı olabilir.

Bu nedenle:

- Model dosyalarının lisansları kontrol edilmelidir.
- Seslerin ticari kullanım koşulları incelenmelidir.
- Üçüncü taraf yazılım bildirimleri korunmalıdır.
- Lisans bilgisi bilinmeyen modeller yeniden dağıtılmamalıdır.

**Projenin nihai lisansı, depo sahibi tarafından ayrıca belirlenmelidir.**

---

# ℹ️ 27. Proje Bilgileri

| Alan | Bilgi |
|---|---|
| Proje adı | Türkçe Sesli Okuyucu |
| Proje türü | Text-to-Speech uygulaması |
| Ana programlama dili | Python |
| Backend | Flask |
| Frontend | HTML / CSS / JavaScript |
| Yerel motorlar | Piper / EMA / Yazgı |
| Çevrim içi motor | Microsoft Edge TTS |
| Hedef platform | Windows |
| Python mimarisi | 64-bit |
| Yerel sunucu | `127.0.0.1:8765` |
| Mevcut çalışma temeli | v2.2 |
| Planlanan geliştirme | v2.3 |

---

<div align="center">

## 🔊 Türkçe Sesli Okuyucu

**Metinden sese, tek arayüzden çoklu motor yönetimi.**

<p>
  <sub>Python tabanlı yerel seslendirme ve model yönetimi projesi.</sub>
</p>

</div>
