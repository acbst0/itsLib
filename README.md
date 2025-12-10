# itsLib - İntihal Tespit Sistemi Python Kütüphanesi

**itsLib**, İntihal Tespit Sistemi (ITS) API'si için geliştirilmiş profesyonel bir Python istemci kütüphanesidir. Sunucularında ITS kurulu olan firmalar için tasarlanmış bu kütüphane, metin benzerliği analizi, intihal tespiti ve toplu metin yönetimi işlemlerini basit ve kullanışlı bir arayüz ile sunar.

---

## 📋 İçindekiler

- [İntihal Tespit Sistemi Nedir?](#intihal-tespit-sistemi-nedir)
- [itsLib Kütüphanesi](#itslib-kütüphanesi)
- [Özellikler](#özellikler)
- [Kurulum](#kurulum)
- [Sistem Gereksinimleri](#sistem-gereksinimleri)
- [Hedef Kitle](#hedef-kitle)
- [Dokümantasyon](#dokümantasyon)

---

## 🎯 İntihal Tespit Sistemi Nedir?

**İntihal Tespit Sistemi (ITS)**, akademik ve profesyonel metinlerde orijinallik kontrolü yapmak için geliştirilmiş gelişmiş bir yazılım sistemidir. Doğal dil işleme (NLP) ve makine öğrenmesi teknolojilerini kullanarak metinler arasındaki benzerlikleri tespit eder.

### ITS'nin Temel İşlevleri

- **📝 Metin Analizi**: Gönderilen metinleri cümle bazında analiz eder
- **🔍 Benzerlik Tespiti**: Sistemdeki diğer metinlerle karşılaştırma yapar
- **📊 Detaylı Raporlama**: Cümle düzeyinde benzerlik yüzdeleri sunar
- **🗺️ Isı Haritası**: Metinler arası benzerlik matrislerini görselleştirir
- **⚡ Vektör Tabanlı Arama**: LaBSE (Language-agnostic BERT Sentence Embedding) ile hızlı benzerlik hesaplama
- **🌐 Çok Dilli Destek**: Türkçe dahil birçok dilde çalışır

### ITS Kullanım Alanları

- **🎓 Akademik Kurumlar**: Öğrenci ödevleri ve tezlerde intihal kontrolü
- **📰 Yayın Kuruluşları**: Makale ve içeriklerin orijinallik kontrolü
- **💼 Kurumsal Şirketler**: Belge ve rapor doğrulama
- **🏛️ Hukuk Büroları**: Döküman benzerlik analizi
- **🔬 Araştırma Merkezleri**: Bilimsel yayın kontrolleri

---

## 📚 itsLib Kütüphanesi

**itsLib**, ITS API'si ile etkileşim için tasarlanmış tam kapsamlı bir Python kütüphanesidir. Sunucularında ITS kurulu olan firmalar, bu kütüphane sayesinde kendi uygulamalarına intihal tespit özelliklerini kolayca entegre edebilirler.

### Neden itsLib?

✅ **Kolay Entegrasyon**: Birkaç satır kod ile ITS sistemini entegre edin  
✅ **Otomatik Batch İşleme**: Büyük veri setlerini otomatik olarak parçalara böler  
✅ **Hata Yönetimi**: Kapsamlı exception handling ile güvenli işlem  
✅ **Görselleştirme**: Matplotlib ile benzerlik haritaları ve grafikler  
✅ **Tam Türkçe Destek**: Türkçe karakterler ve metinlerle sorunsuz çalışır  
✅ **Type Hints**: Modern Python standartlarına uygun kod yapısı  
✅ **SSL Desteği**: Self-signed sertifikalarla çalışabilme  

---

## 🚀 Özellikler

### Client API (İstemci İşlemleri)

İstemci API'si, bireysel metin işlemleri için kullanılır:

- **Metin Kontrolü**: Tek bir metni intihal kontrolüne gönderme
- **Sunucu Durumu**: Sistem durumunu sorgulama
- **Isı Haritası**: Benzerlik haritasını alma
- **Metin Silme**: Sistemden metin silme

### Admin API (Yönetici İşlemleri)

Yönetici API'si, toplu işlemler ve sistem yönetimi için kullanılır:

- **Toplu Yükleme**: Birden fazla metni aynı anda yükleme (otomatik batch desteği)
- **Toplu Silme**: Birden fazla metni aynı anda silme (otomatik batch desteği)
- **İstatistikler**: Sistem istatistiklerini görüntüleme
- **Log Görüntüleme**: Sistem loglarını inceleme
- **Metin Bilgisi**: Belirli bir metin hakkında detaylı bilgi alma

**Otomatik Batch İşleme**: Admin API, büyük veri setlerini otomatik olarak yapılandırılabilir boyutlarda parçalara böler. Bu sayede:
- Sunucuya aşırı yük binmez
- Timeout riskleri minimize edilir
- Her batch arası otomatik bekleme ile rate limiting sağlanır
- Kullanıcı için şeffaf çalışır

### Görselleştirme (ITSVisualizer)

Benzerlik sonuçlarını görsel olarak analiz etmek için görselleştirme araçları:

- **Isı Haritası Grafiği**: Benzerlik matrisini renkli ısı haritası olarak görselleştirme
- **Benzerlik Dağılımı**: Histogram ve box plot ile dağılım analizi
- **En Yüksek Eşleşmeler**: Top N benzerlik grafiği
- **Özet Rapor**: 4 panelli kapsamlı analiz raporu (histogram, box plot, bar chart, istatistik özeti)

---

## 📦 Kurulum

### Temel Kurulum

```bash
pip install -e .
```

### Görselleştirme ile Kurulum

Isı haritası ve grafik özelliklerini kullanmak için:

```bash
pip install -e .[viz]
```

Tüm özellikleri yüklemek için:

```bash
pip install -e .[all]
```

---

## ⚙️ Sistem Gereksinimleri

- **Python**: 3.7 veya üzeri
- **İşletim Sistemi**: Windows, Linux, macOS
- **Temel Bağımlılıklar**:
  - `requests >= 2.28.0`
  - `urllib3 >= 1.26.0`
- **Görselleştirme Bağımlılıkları** (opsiyonel):
  - `matplotlib >= 3.5.0`
  - `numpy >= 1.21.0`

---

## 🎯 Hedef Kitle

Bu kütüphane, **sunucularında İntihal Tespit Sistemi (ITS) kurulu olan** şu tür kuruluşlar için tasarlanmıştır:

- 🎓 **Üniversiteler ve Eğitim Kurumları**
- 📰 **Yayın ve Medya Şirketleri**
- 💼 **Kurumsal İçerik Yönetimi Kullanan Şirketler**
- 🔬 **Araştırma ve Geliştirme Merkezleri**
- 🏛️ **Kamu Kurumları ve Hukuk Büroları**

**Önemli**: Bu kütüphane yalnızca ITS API'si ile iletişim sağlar. Eğer sunucularınızda ITS kurulu değilse, öncelikle İntihal Tespit Sistemi'ni kurmanız gerekmektedir.

---

## 📚 Dokümantasyon

Detaylı kullanım kılavuzu, API referansı ve örnekler için: **[DOCUMENTATION.md](DOCUMENTATION.md)**

**Dokümantasyonda Neler Var:**
- 🚀 Hızlı başlangıç rehberi
- 📖 Tüm metodların detaylı açıklaması
- 🔧 Parametre ve dönüş değerleri
- 💡 6 farklı gerçek dünya kullanım örneği
- ⚠️ Hata yönetimi ve exception handling
- 🎨 Görselleştirme kılavuzu
- ✅ Best practices ve optimizasyon önerileri
- 🔍 Troubleshooting kılavuzu

---

## 🤝 Destek ve Katkı

Sorularınız, önerileriniz veya hata bildirimleri için proje repository'sini kullanabilirsiniz.

---

## 📄 Lisans

Bu kütüphane, İntihal Tespit Sistemi projesinin bir parçasıdır.

---

**Versiyon:** 1.0.0  
**Son Güncelleme:** Aralık 2025
