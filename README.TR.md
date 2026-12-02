<!--
╔══════════════════════════════════════════════════════════════════════╗
║                       TÜRKÇE SESLİ OKUYUCU                           ║
║                 Professional GitHub Documentation                   ║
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
  <a href="https://www.microsoft.com/windows">
    <img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  </a>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12">
  </a>
  <a href="https://flask.palletsprojects.com/">
    <img src="https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  </a>
  <a href="#turkce-karakter-ve-unicode-destegi">
    <img src="https://img.shields.io/badge/Language-Turkish-E30A17?style=for-the-badge" alt="Turkish">
  </a>
</p>

<p>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Architecture-64--bit-blue?style=flat-square" alt="64-bit Architecture">
  </a>
  <a href="#uygulama-arayuzu">
    <img src="https://img.shields.io/badge/Interface-Web%20UI-purple?style=flat-square" alt="Web UI">
  </a>
  <a href="#desteklenen-ses-motorlari">
    <img src="https://img.shields.io/badge/Engines-Multi--Engine-success?style=flat-square" alt="Multi Engine">
  </a>
  <a href="#ses-motorlarinin-calisma-prensibi">
    <img src="https://img.shields.io/badge/Operating%20Mode-Local%20%2B%20Online-orange?style=flat-square" alt="Local and Online">
  </a>
</p>

</div>

---

<a id="icindekiler"></a>

# 📖 İçindekiler

- [1. Proje Hakkında](#proje-hakkinda)
- [2. Projenin Amacı](#projenin-amaci)
- [3. Temel Özellikler](#temel-ozellikler)
- [4. Desteklenen Ses Motorları](#desteklenen-ses-motorlari)
- [5. Sistem Mimarisi](#sistem-mimarisi)
- [6. Teknoloji ve Yazılım Altyapısı](#teknoloji-ve-yazilim-altyapisi)
- [7. Sistem Gereksinimleri](#sistem-gereksinimleri)
- [8. Proje Dizin Yapısı](#proje-dizin-yapisi)
- [9. Kurulum](#kurulum)
- [10. Uygulamanın Çalıştırılması](#uygulamanin-calistirilmasi)
- [11. Ses Motorlarının Çalışma Prensibi](#ses-motorlarinin-calisma-prensibi)
- [12. Konuşma Hızı Yönetimi](#konusma-hizi-yonetimi)
- [13. Türkçe Karakter ve Unicode Desteği](#turkce-karakter-ve-unicode-destegi)
- [14. Model Yönetimi](#model-yonetimi)
- [15. Depolama ve Dosya Yönetimi](#depolama-ve-dosya-yonetimi)
- [16. Uygulama Arayüzü](#uygulama-arayuzu)
- [17. API ve Backend Yapısı](#api-ve-backend-yapisi)
- [18. Loglama ve Hata Yönetimi](#loglama-ve-hata-yonetimi)
- [19. Performans ve Kaynak Yönetimi](#performans-ve-kaynak-yonetimi)
- [20. Güvenlik ve Gizlilik](#guvenlik-ve-gizlilik)
- [21. Test ve Doğrulama](#test-ve-dogrulama)
- [22. Geliştirme ve Katkıda Bulunma](#gelistirme-ve-katkida-bulunma)
- [23. Sürüm Geçmişi](#surum-gecmisi)
- [24. Yol Haritası](#yol-haritasi)
- [25. Bilinen Sınırlamalar](#bilinen-sinirlamalar)
- [26. Lisans ve Üçüncü Taraf Bileşenler](#lisans-ve-ucuncu-taraf-bilesenler)
- [27. Proje Bilgileri](#proje-bilgileri)

---

<a id="proje-hakkinda"></a>

# 🔊 1. Proje Hakkında

Türkçe Sesli Okuyucu, metinlerin farklı yapay ses sentezleme teknolojileri kullanılarak ses dosyalarına dönüştürülmesini sağlayan, Windows odaklı bir masaüstü yardımcı uygulamasıdır.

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

<a id="projenin-amaci"></a>

# 🎯 2. Projenin Amacı

Projenin geliştirilmesindeki temel amaç, farklı ses sentezleme sistemlerinin ayrı ayrı kurulması ve yönetilmesi ihtiyacını azaltarak bunları tek bir uygulama içerisinde birleştirmektir.

## Tasarım hedefleri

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

## Tasarım prensipleri

1. **Modülerlik:** Her ses motoru kendi çalışma düzenine sahip olmalıdır.
2. **Bağımsızlık:** Bir motorun hatası diğer motorların kullanımını gereksiz yere etkilememelidir.
3. **Yerel kontrol:** Yerel motorların model dosyaları proje içerisinde yönetilebilmelidir.
4. **Performans:** Gereksiz arka plan işlemlerinden kaçınılmalıdır.
5. **Şeffaflık:** Kurulum, doğrulama ve hata durumları kullanıcıya açıkça gösterilmelidir.
6. **Uyumluluk:** Mevcut özellikler sonraki sürümlerde korunmalıdır.

---

<a id="temel-ozellikler"></a>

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

Yerel çalışma durumu, ilgili motorun bütün bağımlılıklarının ve model dosyalarının bilgisayarda bulunmasına bağlıdır.

## 3.3. Çevrim içi ses sentezleme

Microsoft Edge TTS üzerinden çevrim içi ses üretimi gerçekleştirilebilir.

Çevrim içi motorun kullanılabilmesi için internet bağlantısı gereklidir.

## 3.4. Model kurulumu

Yerel ses motorlarının gerekli model dosyaları uygulama tarafından yönetilebilir.

## 3.5. Model doğrulama

Kurulu model dosyalarının kullanılabilirliği ayrı bir işlemle kontrol edilebilir.

Kurulum ve doğrulama işlemleri birbirinden farklıdır:

- **Kurulum:** Model dosyalarının edinilmesi ve uygun konuma yerleştirilmesi.
- **Doğrulama:** Model dosyalarının, yapılandırmaların ve gerekli bağımlılıkların kontrol edilmesi.

Bir modelin yalnızca dosyalarının bulunması, başarıyla ses üretebildiğini kanıtlamaz.

## 3.6. Seslendirme

Kullanıcı metnini seçilen motor ve ses profili üzerinden seslendirebilir.

## 3.7. Ses dosyası yönetimi

Üretilen ses dosyaları proje içerisindeki çıktı dizininde saklanabilir.

## 3.8. Depolama yönetimi

Model ve önbellek dizinlerinin depolama kullanımlarının görüntülenmesi hedeflenir.

## 3.9. Konuşma hızı

Ses motorunun gerçekten desteklediği ölçüde konuşma hızı ayarlanabilir.

## 3.10. Hata kayıtları

Uygulama sırasında oluşan hataların log dosyasında saklanması amaçlanır.

---

<a id="desteklenen-ses-motorlari"></a>

# 🎙️ 4. Desteklenen Ses Motorları

## 4.1. Piper TTS

[Piper TTS](https://github.com/rhasspy/piper), yerel olarak çalışan bir Text-to-Speech çözümüdür.

Projede kullanılan Piper ses profilleri:

| Ses profili | Motor | Çalışma şekli |
|---|---|---|
| DFKI | Piper | Yerel |
| Fahrettin | Piper | Yerel |
| Fettah | Piper | Yerel |

### Piper'ın temel özellikleri

- Yerel ses sentezleme.
- Model dosyalarının bilgisayarda saklanması.
- Gerekli bileşenler kurulduğunda internet bağlantısı olmadan çalışma.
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

Bu nedenle Piper testleri iki ayrı konuyu kapsamalıdır:

1. Türkçe karakterlerin doğru aktarılması.
2. Üretilen sesin Türkçe telaffuz bakımından doğru olması.

Piper'ın kullanılan sürümünde desteklenen komut satırı parametreleri ve fonemleştirme seçenekleri ayrıca doğrulanmalıdır.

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
- Model ve önbellek kullanımının birbirinden ayrılması.

EMA'nın kullandığı kesin model dosyaları, paket adı, model tanımlayıcıları ve API parametreleri ilgili sürümün kaynak kodu ve dokümantasyonuyla belirlenmelidir.

EMA'nın çalışma biçimi doğrulanmadan belirli bir model mimarisi veya bağımlılık kesin gereksinim olarak tanımlanmamalıdır.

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
- Gerekli bağımlılıkların kontrol edilmesi.

Yazgı'nın kesin model mimarisi, kullandığı Python paketi, model tanımlayıcıları ve parametreleri kaynak koduyla doğrulanmalıdır.

---

## 4.4. Microsoft Edge TTS

[Microsoft Edge TTS](https://github.com/rany2/edge-tts), çevrim içi çalışan ses sentezleme sistemidir.

Projede kullanılan Türkçe ses profilleri:

| Görünen ad | Ses tanımlayıcısı |
|---|---|
| Emel | `tr-TR-EmelNeural` |
| Ahmet | `tr-TR-AhmetNeural` |

### Edge TTS özellikleri

- Çevrim içi ses sentezleme.
- Türkçe ses profilleri.
- Yerel model indirme ihtiyacının bulunmaması.
- Desteklenen hız parametresi üzerinden konuşma hızının ayarlanabilmesi.

### Önemli

Edge TTS çevrim içi bir hizmettir.

Bu nedenle:

- İnternet bağlantısı gerektirir.
- Yerel Piper modeli gibi çalışmaz.
- Emel ve Ahmet için ayrıca yerel model dosyası saklanması gerekmez.
- Hizmetin kullanılabilirliği dış servis koşullarına bağlıdır.
- İnternet kesintisi veya hizmet tarafındaki değişiklikler ses üretimini etkileyebilir.

---

<a id="sistem-mimarisi"></a>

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

    F --> J["Ses Çıktısı"]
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

Motorlar arasında ortak bir arayüz oluşturulabilir. Ancak motorlara özel parametreler kendi entegrasyonlarında korunmalıdır.

## 5.4. Dosya sistemi katmanı

Ses modelleri, önbellekler, çıktı dosyaları ve loglar birbirinden ayrılmalıdır.

Bu yaklaşım model yönetimini kolaylaştırır ve farklı motorların dosyalarının birbirine karışmasını önler.

---

<a id="teknoloji-ve-yazilim-altyapisi"></a>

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

Sanal ortamın yeniden oluşturulabilmesi için gerekli bağımlılıklar `requirements.txt` ve varsa `requirements-optional.txt` dosyalarında tutulmalıdır.

---

<a id="sistem-gereksinimleri"></a>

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
- Ses sentezleme işlemi yerel model çalıştırmayla aynı kaynak tüketim yapısına sahip değildir.
- Yerel model yükleme ihtiyacı bulunmaz.

**Not:** Bütün ses motorları için tek bir minimum RAM veya işlemci gereksinimi vermek doğru değildir. Donanım gereksinimleri kullanılan modeller üzerinden değerlendirilmelidir.

---

<a id="proje-dizin-yapisi"></a>

# 📁 8. Proje Dizin Yapısı

Aşağıdaki yapı, v2.3 için hedeflenen mantıksal proje organizasyonudur.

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
│   │   ├── Cache/
│   │   └── Model/
│   │
│   ├── Yazgi/
│   │   ├── Cache/
│   │   └── Model/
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

**Önemli:** Bu şema hedeflenen organizasyonu gösterir. Gerçek kaynak kodunda kullanılmayan klasörler veya farklı adlandırmalar bulunabilir. Bir klasörün bu şemada yer alması, mevcut sürümde mutlaka oluşturulduğu anlamına gelmez.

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

<a id="kurulum"></a>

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

**Not:** Kullanılan Python paketlerinin sürümleri proje bağımlılık dosyalarıyla eşleştirilmelidir. Buradaki sürüm bilgileri geliştirme ortamında bildirilen sürümlerdir; her yeni kurulumda aynı sürümlerin otomatik kurulacağı anlamına gelmez.

---

<a id="uygulamanin-calistirilmasi"></a>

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

Uygulamanın farklı cihazlardan erişilebilir olması gerekiyorsa ağ erişimi ayrıca ve güvenlik önlemleriyle yapılandırılmalıdır.

---

<a id="ses-motorlarinin-calisma-prensibi"></a>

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
    F --> G["Ses verisi"]
    G --> H["Çıktı dosyasına kaydetme"]
    H --> I["Ses oynatma veya indirme"]
```

## 11.1. Metin doğrulama

Seslendirme öncesinde metnin boş olup olmadığı ve kullanılabilirliği kontrol edilmelidir.

Ayrıca desteklenmeyen veya geçersiz girişler uygun hata mesajlarıyla bildirilmelidir.

## 11.2. Motor seçimi

Kullanıcı tarafından seçilen ses motoru belirlenir.

## 11.3. Ses profili seçimi

Motorun desteklediği ses profili seçilir.

Bir motorun ses profili diğer motorun profil tanımlayıcısıyla karıştırılmamalıdır.

## 11.4. Sentezleme

Metin, ilgili motorun desteklediği yöntemle ses verisine dönüştürülür.

## 11.5. Çıktı

Oluşturulan ses dosyası uygulamanın çıktı dizinine kaydedilir.

## 11.6. Ses oynatma

Ses dosyası, uygulamanın kullandığı oynatma altyapısı üzerinden dinletilebilir.

Ses üretimi ile ses oynatma birbirinden ayrı işlemler olarak değerlendirilmelidir.

---

<a id="konusma-hizi-yonetimi"></a>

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

Piper'ın kullanılan sürümünde `length_scale` parametresi destekleniyorsa genel dönüşüm yaklaşımı şu şekildedir:

```python
length_scale = 1.0 / speed
```

Örnek:

```text
0.50× → 2.00
1.00× → 1.00
1.50× → 0.67
2.00× → 0.50
```

Bu dönüşüm, ilgili Piper sürümünde parametrenin desteklendiği ve entegrasyonun aynı anlamı kullandığı doğrulandıktan sonra uygulanmalıdır.

### EMA ve Yazgı

Her motorun kendi API dokümantasyonu incelenerek hız desteği uygulanmalıdır.

Bir motorun hız parametresini desteklemediği durumda kullanıcıya gerçek dışı bir hız değişikliği uygulanmış gibi gösterilmemelidir.

### Ortak hız arayüzü

Kullanıcı arayüzünde ortak bir hız slider'ı bulunabilir. Ancak backend tarafında her motorun kendi hız dönüşüm mekanizması kullanılmalıdır.

Slider değerinin gönderilmesi, motorun bu değeri gerçekten uyguladığı anlamına gelmez. Motor desteği ve işlem sonucu doğrulanmalıdır.

---

<a id="turkce-karakter-ve-unicode-destegi"></a>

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

Piper için örnek ortam yapılandırması:

```python
import os

env = os.environ.copy()

env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"
```

Alt süreçte metin aktarımı gerektiğinde UTF-8 baytları kullanılmalı ve çıktı açıkça UTF-8 olarak çözülmelidir.

Örnek:

```python
text = "Çağrı, çiçek, düğün ve güzel Türkçe."

encoded_text = text.encode("utf-8")
decoded_text = encoded_text.decode("utf-8")
```

Bu yöntem metin aktarımını düzenler ancak fonemleştirme veya telaffuz kalitesini garanti etmez.

## 13.3. Türkçe telaffuz ve fonemleştirme

Türkçe karakterlerin doğru görünmesi, ses motorunun kelimeleri doğru telaffuz edeceği anlamına gelmez.

Özellikle Piper tarafında:

- Modelin dil desteği.
- Modelin eğitim verisi.
- eSpeak-NG yapılandırması.
- Fonemleştirme yöntemi.
- Modelin kullandığı ses ve dil tanımlayıcıları.

birlikte değerlendirilmelidir.

## 13.4. Türkçe test metni

Aşağıdaki cümle, karakter ve telaffuz testlerinde kullanılmalıdır:

```text
Çağrı, çiçek, düğün, güzel, ışık, öğretmen, öğrenci,
şarkı, üç küçük çocuk bugün Türkçe konuşuyor.
```

Test iki ayrı aşamadan oluşmalıdır:

1. Türkçe karakterlerin motor tarafından doğru alınması.
2. Üretilen sesin Türkçe telaffuz bakımından dinlenerek doğrulanması.

---

<a id="model-yonetimi"></a>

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

## Model durumları

Model yönetiminde aşağıdaki durumların birbirinden ayrılması önerilir:

| Durum | Açıklama |
|---|---|
| Kurulu değil | Gerekli model dosyaları bulunmuyor |
| Kuruluyor | Model edinme veya yerleştirme işlemi devam ediyor |
| Kurulu | Gerekli dosyalar mevcut |
| Doğrulanıyor | Kullanılabilirlik kontrolü devam ediyor |
| Doğrulandı | Modelin doğrulama işlemi başarılı |
| Hatalı | Model veya bağımlılık kontrolü başarısız |
| Eksik | Gerekli dosyalardan bazıları bulunmuyor |

Bu durumlar gerçek kontrol sonuçlarına dayanmalıdır. Sadece dosya varlığı kontrol edilerek modelin tamamen çalışır olduğu belirtilmemelidir.

---

<a id="depolama-ve-dosya-yonetimi"></a>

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
│   ├── Cache/
│   └── Model/
│
├── Yazgi/
│   ├── Cache/
│   └── Model/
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

Önerilen geçiş yaklaşımı:

1. Eski önbellek dizininin tespit edilmesi.
2. Mevcut dosyaların korunması.
3. Yeni motor dizinlerinin oluşturulması.
4. Motorların yeni dizinleri kullanacak şekilde yapılandırılması.
5. Eski dosyaların kullanım durumunun kontrol edilmesi.
6. Güvenli olduğu doğrulanmadan eski dosyaların silinmemesi.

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

## Çıktı dosyaları

Üretilen ses dosyaları:

```text
outputs/
```

dizininde tutulabilir.

Dosya adları oluşturulurken çakışmalar önlenmeli, geçersiz karakterler temizlenmeli ve dosya uzantısı gerçek ses formatıyla eşleşmelidir.

---

<a id="uygulama-arayuzu"></a>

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
- Kullanılamayan motor veya model seçenekleri açıkça belirtilmelidir.
- İşlem devam ederken aynı işlemin tekrar başlatılması kontrol edilmelidir.

---

<a id="api-ve-backend-yapisi"></a>

# 🔌 17. API ve Backend Yapısı

Flask, frontend ile ses motorları arasındaki iletişimi sağlar.

Bilinen API uç noktaları:

| Endpoint | İşlev |
|---|---|
| `/api/speak` | Metin seslendirme |
| `/api/install/<id>` | Model kurulumu |
| `/api/verify` | Model doğrulama |

**Not:** Aşağıdaki uç noktalar proje dokümantasyonunda bilinen arayüzlerdir. HTTP metotları, JSON alanları ve kesin yanıt şemaları mevcut kaynak koduyla doğrulanmadan sabit API sözleşmesi olarak kabul edilmemelidir.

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

Beklenen sorumluluklar:

- Metnin boş olup olmadığını kontrol etmek.
- Seçilen motorun geçerli olup olmadığını doğrulamak.
- Ses profilini kontrol etmek.
- Hız değerini doğrulamak.
- Motorun ses üretimini başlatmak.
- Oluşturulan dosyayı güvenli şekilde kaydetmek.
- İşlem sonucunu frontend'e bildirmek.

## 17.2. `/api/install/<id>`

Belirlenen model veya ses profilinin kurulum işlemini başlatmak için kullanılır.

Kurulum sırasında:

- Model kimliği doğrulanmalıdır.
- Hedef dosya yolu kontrol edilmelidir.
- İndirme hataları yönetilmelidir.
- Dosya bütünlüğü kontrol edilmelidir.
- Mevcut dosyalar gereksiz yere üzerine yazılmamalıdır.

## 17.3. `/api/verify`

Kurulu modelin doğrulama işlemini gerçekleştirir.

Doğrulama, yalnızca dosya varlığıyla sınırlı kalmamalıdır. Mümkün olduğunda motorun başlatılması ve örnek ses üretimi de kontrol edilmelidir.

## API geliştirme standartları

API uç noktalarında aşağıdaki konulara dikkat edilmelidir:

- Geçersiz girdilerin reddedilmesi.
- Eksik parametrelerin kontrol edilmesi.
- Hata durumlarının uygun HTTP yanıtlarıyla bildirilmesi.
- Dosya yollarının güvenli biçimde kontrol edilmesi.
- Uzun işlemlerin kullanıcı arayüzünü kilitlememesi.
- İşlem sonuçlarının anlaşılır biçimde döndürülmesi.
- Beklenmeyen hataların loglanması.
- Kullanıcı girdilerinin doğrudan sistem komutlarına eklenmemesi.

### API yanıtları için önerilen yapı

Aşağıdaki örnekler standartlaştırma önerisidir; mevcut uygulamanın gerçek yanıt şeması olarak değerlendirilmemelidir.

Başarılı işlem:

```json
{
  "success": true,
  "message": "Seslendirme işlemi tamamlandı.",
  "data": {
    "file": "outputs/example.mp3"
  }
}
```

Hatalı işlem:

```json
{
  "success": false,
  "message": "Ses üretimi başarısız oldu.",
  "error": {
    "code": "TTS_GENERATION_FAILED"
  }
}
```

---

<a id="loglama-ve-hata-yonetimi"></a>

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
- Ağ bağlantısı sorunları.
- Model indirme hataları.

## Loglama seviyeleri

| Seviye | Kullanım |
|---|---|
| DEBUG | Ayrıntılı hata ayıklama bilgileri |
| INFO | Normal işlem bilgileri |
| WARNING | Beklenmeyen ancak yönetilebilir durumlar |
| ERROR | İşlemin başarısız olduğu durumlar |
| CRITICAL | Uygulamanın çalışmasını etkileyen ciddi hatalar |

## Loglama ilkeleri

- Gerçek hatalar kaydedilmelidir.
- Hata mesajları anlamlı olmalıdır.
- Tekrarlayan gereksiz sorgular log dosyasını şişirmemelidir.
- Hassas bilgiler loglara yazılmamalıdır.
- Beklenmeyen hatalar sessizce yutulmamalıdır.
- Alt süreçlerin hata kodları kontrol edilmelidir.
- Gereksiz büyük metin içerikleri loglara yazılmamalıdır.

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

<a id="performans-ve-kaynak-yonetimi"></a>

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

### Dosya yönetimi

Geçici ses dosyaları ve kullanılmayan önbellekler kontrollü biçimde yönetilmelidir.

### Alt süreç yönetimi

Harici motor süreçleri işlem tamamlandığında veya hata oluştuğunda uygun şekilde sonlandırılmalıdır.

## Performans yaklaşımı

```text
Daha az gereksiz işlem
        +
Kontrollü model yükleme
        +
Optimize edilmiş sorgular
        +
Sade kullanıcı arayüzü
        +
Kontrollü bellek kullanımı
        =
Daha verimli çalışma
```

## Performans ölçümü

Performans iyileştirmeleri yalnızca tahminlere dayanmamalıdır.

Mümkün olduğunda şu değerler ölçülmelidir:

- Uygulamanın başlangıç süresi.
- Motorun ilk yüklenme süresi.
- Ses üretim süresi.
- İşlem sırasında CPU kullanımı.
- İşlem sırasında RAM kullanımı.
- Model ve önbellek boyutları.
- Uzun süreli çalışmada bellek artışı.

---

<a id="guvenlik-ve-gizlilik"></a>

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

Dosya silme işlemlerinde hedef dizin, izin verilen proje dizinleriyle sınırlandırılmalıdır.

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
- Gizli anahtarlar ve erişim bilgileri.

## 20.5. Önerilen `.gitignore`

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyd

# Virtual environment
.venv/
venv/
env/

# Temporary files
*.tmp
*.temp
*.bak

# Audio output
outputs/*
!outputs/.keep

# Logs
logs/*
!logs/.keep

# Model files
voices/**/*.onnx
voices/**/*.pth
voices/**/*.pt
voices/**/*.safetensors

# Cache
voices/**/Cache/
voices/**/cache/

# Environment and secrets
.env
.env.*
!.env.example

# IDE
.vscode/
.idea/

# Operating system
Thumbs.db
.DS_Store
desktop.ini
```

**Not:** Bu `.gitignore` örneği öneri niteliğindedir. Projenin model dağıtım politikası ve gerçek dosya yapısına göre düzenlenmelidir.

---

<a id="test-ve-dogrulama"></a>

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
- Durum yenileme.
- Depolama bilgisi.

## 21.7. Hata senaryoları

Aşağıdaki durumlar da test edilmelidir:

- İnternet bağlantısının kesilmesi.
- Model dosyasının silinmesi.
- Bozuk model yapılandırması.
- Desteklenmeyen ses profilinin seçilmesi.
- Boş metin gönderilmesi.
- Geçersiz hız değeri gönderilmesi.
- Çıktı dizinine yazma izninin bulunmaması.
- Ses motorunun başlatılamaması.
- Aynı işlemin birden fazla kez başlatılması.

## 21.8. ZIP bütünlük testi

Dağıtım öncesinde ZIP dosyası açılabilirlik ve dosya bütünlüğü açısından kontrol edilmelidir.

Ayrıca:

- Gereksiz sanal ortam dosyaları dışarıda bırakılmalıdır.
- Kişisel loglar eklenmemelidir.
- Gizli bilgiler kontrol edilmelidir.
- README ve kurulum dosyaları arşivde bulunmalıdır.

---

<a id="gelistirme-ve-katkida-bulunma"></a>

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
- Mevcut özellikler korunarak geliştirme yapılmalıdır.
- Yeni bağımlılıklar gereksiz yere eklenmemelidir.

## Değişikliklerin doğrulanması

Her geliştirmeden sonra:

- Uygulamanın başlatılması.
- Ses motorlarının kontrol edilmesi.
- Türkçe karakter testlerinin yapılması.
- API işlemlerinin kontrol edilmesi.
- Model yönetiminin test edilmesi.
- Önceki özelliklerin çalışmaya devam ettiğinin doğrulanması.

önerilir.

---

<a id="surum-gecmisi"></a>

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

**Önemli:** v2.3, bu maddelerin uygulanıp doğrulanması tamamlanmadan yayımlanmış sürüm olarak değerlendirilmemelidir.

Sürüm numaraları ve değişiklik kayıtları gerçek yayınlarla eşleştirilmelidir.

---

<a id="yol-haritasi"></a>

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
- [ ] Daha kapsamlı test altyapısı.
- [ ] Kullanıcı tercihlerini saklama.
- [ ] Daha gelişmiş ses dosyası yönetimi.
- [ ] Yeni ses formatları için destek.
- [ ] Motorların performans karşılaştırması.
- [ ] Daha kapsamlı geliştirici dokümantasyonu.

Yol haritasındaki maddeler planlanan geliştirmelerdir. Tamamlanmış özellikler olarak değerlendirilmemelidir.

---

<a id="bilinen-sinirlamalar"></a>

# ⚠️ 25. Bilinen Sınırlamalar

Uygulamanın bazı özellikleri kullanılan ses motoruna, model dosyalarına ve sistem yapılandırmasına bağlıdır.

Bu nedenle bütün motorların aynı özelliklere sahip olduğu varsayılmamalıdır.

## 25.1. Motorlar arasındaki farklılıklar

Her ses motorunun:

- Model mimarisi.
- Ses profilleri.
- Hız kontrol yöntemi.
- Çıktı formatı.
- Bağımlılıkları.
- İşlem süresi.
- Bellek kullanımı.

birbirinden farklı olabilir.

Bu nedenle ortak arayüz kullanılması, bütün motorların aynı teknik özelliklere sahip olduğu anlamına gelmez.

## 25.2. İnternet bağımlılığı

Piper gibi yerel motorlar gerekli bileşenler kurulduktan sonra çevrim dışı çalışabilir.

Microsoft Edge TTS ise çevrim içi hizmettir ve internet bağlantısı gerektirir.

EMA ve Yazgı'nın çevrim dışı çalışma durumu, ilgili motorların gerçek çalışma biçimi ve bağımlılıklarına göre değerlendirilmelidir.

## 25.3. Türkçe telaffuz kalitesi

Türkçe karakterlerin doğru aktarılması, doğru telaffuz için tek başına yeterli değildir.

Ses kalitesi ve telaffuz doğruluğu kullanılan modelin dil desteğine, eğitim verisine ve fonemleştirme yöntemine bağlıdır.

## 25.4. Donanım gereksinimleri

Yerel modellerin RAM ve CPU gereksinimleri farklıdır.

Büyük modeller daha fazla sistem kaynağı kullanabilir.

## 25.5. Model dosyaları

Model dosyaları her zaman uygulama kaynak kodunun içerisinde bulunmayabilir.

Bazı modellerin ayrıca indirilmesi veya kurulması gerekebilir.

## 25.6. Üçüncü taraf hizmetler

Edge TTS gibi çevrim içi hizmetlerin kullanılabilirliği, hizmet sağlayıcısının altyapısına ve koşullarına bağlıdır.

## 25.7. Sürüm uyumluluğu

Python paketleri, model dosyaları ve ses motorları arasında sürüm uyumsuzlukları oluşabilir.

Bu nedenle kurulum sırasında kullanılan sürümler kontrol edilmelidir.

## 25.8. Teknik doğrulama gereksinimi

EMA ve Yazgı'nın kesin model mimarisi, parametreleri ve bağımlılıkları kaynak kodu ve ilgili dokümantasyon üzerinden doğrulanmalıdır.

Bu dokümanda doğrulanmamış teknik ayrıntılar kesin uygulama özelliği olarak sunulmamıştır.

---

<a id="lisans-ve-ucuncu-taraf-bilesenler"></a>

# 📄 26. Lisans ve Üçüncü Taraf Bileşenler

Bu proje farklı açık kaynak yazılımlardan ve üçüncü taraf ses teknolojilerinden yararlanabilir.

Her bileşenin lisansı kendi geliştiricisi veya dağıtıcısı tarafından belirlenir.

## Kullanılan veya ilişkilendirilen teknolojiler

| Bileşen | Kaynak |
|---|---|
| Python | https://www.python.org/ |
| Flask | https://flask.palletsprojects.com/ |
| Piper | https://github.com/rhasspy/piper |
| Edge TTS | https://github.com/rany2/edge-tts |
| Pygame | https://www.pygame.org/ |

## Model lisansları

Ses motorlarının yazılım lisansı ile kullanılan ses modellerinin lisansı aynı olmak zorunda değildir.

Özellikle model dosyaları için:

- Modelin kaynak sayfası.
- Model lisansı.
- Ticari kullanım koşulları.
- Yeniden dağıtım koşulları.
- Atıf gereklilikleri.

ayrıca kontrol edilmelidir.

Bir modelin ücretsiz indirilebilmesi, ticari kullanım veya yeniden dağıtım izni bulunduğu anlamına gelmez.

## Proje lisansı

Proje için bir lisans dosyası yayımlanmadan önce lisans tercihi belirlenmelidir.

Örneğin MIT lisansı tercih edilirse depo kök dizininde `LICENSE` dosyası bulunmalı ve ilgili lisans metni eksiksiz eklenmelidir.

**Önemli:** Projenin lisansı belirlenmeden README içerisinde kesin bir lisans türü ilan edilmemelidir.

---

<a id="proje-bilgileri"></a>

# ℹ️ 27. Proje Bilgileri

| Bilgi | Değer |
|---|---|
| Proje adı | Türkçe Sesli Okuyucu |
| İngilizce adı | Turkish Text-to-Speech Reader |
| Proje türü | Masaüstü yardımcı uygulaması |
| Kullanıcı arayüzü | Yerel Web UI |
| Backend | Python / Flask |
| Ana platform | Windows |
| Python sürümü | 3.12.x |
| Mimari | 64-bit |
| Mevcut çalışma temeli | v2.2 |
| Planlanan sürüm | v2.3 |
| Dil | Türkçe |
| Ses teknolojisi | Multi-Engine TTS |

## Geliştirici

**Kemal Kalender**

## GitHub

GitHub kullanıcı adı:

```text
efem360
```

GitHub profil adresi:

https://github.com/efem360

Proje deposunun adı ve doğrudan bağlantısı yayımlanırken gerçek GitHub depo adresiyle eşleştirilmelidir.

---

<div align="center">

## 🔊 Türkçe Sesli Okuyucu

**Metinden sese, farklı teknolojileri tek bir platformda birleştirme hedefi.**

<sub>Turkish Text-to-Speech Reader · Python · Flask · Multi-Engine TTS</sub>

</div>

---

<!--
DOCUMENTATION NOTES

1. README içindeki bölüm bağlantıları açık HTML anchor kullanır.
2. Shields.io görsellerinde img src alanı doğrudan URL içerir.
3. Tıklanabilir rozetler gerçek hedeflerle a href üzerinden bağlanır.
4. Planlanan özellikler mevcut özelliklerden ayrılmıştır.
5. Örnek API yanıtları gerçek API sözleşmesi olarak sunulmamıştır.
6. Gerçek proje dizini kaynak koduyla karşılaştırılmalıdır.
7. Model lisansları yazılım lisanslarından ayrı değerlendirilmelidir.
8. README içindeki teknik bilgiler sürüm güncellemelerinde yeniden doğrulanmalıdır.
-->
