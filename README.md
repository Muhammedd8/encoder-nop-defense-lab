cat > README.md <<'EOF'
# Kodlama, NOP ve Hash Analiz Laboratuvarı

## 1. Proje Hakkında

Bu proje, veri kodlama yöntemlerini, NOP kavramını, imza tabanlı tespit yöntemlerini ve SHA-256 hash algoritmasını incelemek amacıyla geliştirilmiş Python tabanlı bir siber güvenlik laboratuvarıdır.

Deneylerde yalnızca zararsız ve sentetik veriler kullanılmaktadır.

## 2. Projenin Amaçları

- Base64, Hex ve URL kodlama yöntemlerini incelemek.
- Kodlama işlemlerinin dosya boyutuna etkisini ölçmek.
- Veri dönüşümlerinin SHA-256 hash değerlerine etkisini karşılaştırmak.
- Ham imza taraması ile normalize edilmiş imza taramasını incelemek.
- NOP kavramını güvenli veri analizi kapsamında ele almak.
- Deney sonuçlarını CSV dosyasına kaydetmek ve grafiklerle görselleştirmek.

## 3. Kuramsal Bilgiler

### 3.1. Veri Kodlama

Kodlama, verinin başka bir gösterim biçimine dönüştürülmesidir. Şifreleme değildir ve tek başına veri gizliliği sağlamaz.

Bu projede üç yöntem incelenmektedir:

- **Base64:** Veriyi 64 karakterlik bir alfabe kullanarak temsil eder.
- **Hex:** Her baytı iki hexadecimal karakter ile gösterir.
- **URL Encoding:** URL içerisinde özel anlam taşıyan karakterleri yüzde kodlamasıyla temsil eder.

Uygun çözme işlemi uygulandığında orijinal veri elde edilebilir.

### 3.2. NOP Kavramı

NOP, "No Operation" ifadesinin kısaltmasıdır ve işlem yapmama anlamına gelir.

x86 mimarisinde 0x90 baytı NOP komutunu temsil eder. Bu projede 0x90 baytları yalnızca veri olarak üretilip analiz edilir; hiçbir şekilde komut olarak çalıştırılmaz.

### 3.3. İmza Tabanlı Tespit

İmza tabanlı tespit, önceden belirlenmiş bir veri dizisinin dosya veya veri içerisinde aranmasıdır.

Projede iki yöntem karşılaştırılır:

- **Ham tarama:** İmzayı mevcut bayt dizisi içerisinde doğrudan arar.
- **Normalize edilmiş tarama:** Base64, Hex ve URL kodlamalarını çözmeyi deneyerek imzayı arar.

Deney, kodlanmış verilerde ham taramanın imzayı bulamayabileceğini, uygun çözümleme işlemlerinin ise bilinen imzanın tespit edilmesini sağlayabileceğini göstermektedir.

Bu uygulama eğitim amaçlı basitleştirilmiş bir örnektir; gerçek bir güvenlik tarama sistemi değildir.

### 3.4. SHA-256 Hash Algoritması

SHA-256, veriden sabit uzunlukta özet değer üreten kriptografik bir hash algoritmasıdır. Çıktısı 256 bit, yani 64 hexadecimal karakter uzunluğundadır.

Girdi verisinin baytlarında meydana gelen değişiklikler genellikle farklı hash değerleri oluşturur.

Bu projede kodlama yöntemleri dosyanın bayt içeriğini değiştirdiği için SHA-256 değerlerinin de değişmesi beklenmektedir.

Farklı hash değeri tek başına verinin zararlı olduğunu göstermez.

## 4. Deneysel Yöntem

Deneylerde aşağıdaki sentetik metin kullanılmaktadır:

`CYBERLAB TEST SIGNATURE 2026!`

Bu metinden Base64, Hex ve URL biçimlerinde üç farklı dosya oluşturulur.

Her dosya için şu bilgiler hesaplanır:

- Dosya boyutu (bayt)
- SHA-256 hash değeri
- Ham imza taraması sonucu
- Normalize edilmiş imza taraması sonucu

Ayrıca 100 adet 0x90 baytından oluşan veri üretilerek bayt sayısı ve SHA-256 değeri analiz edilir.

## 5. Deney Sonuçları

Deney sonucunda aşağıdaki dosyalar oluşturulur:

- `data/original/test_sample.txt`
- `data/generated/base64.txt`
- `data/generated/hex.txt`
- `data/generated/url.txt`
- `results/hash_results.csv`
- `results/figures/file_sizes.png`
- `results/figures/detection_results.png`

Beklenen imza tespit sonuçları:

| Veri Türü | Ham Tespit | Normalize Edilmiş Tespit |
|---|---|---|
| Orijinal | True | True |
| Base64 | False | True |
| Hex | False | True |
| URL | False | True |

### Grafikler

**Dosya boyutları:** `results/figures/file_sizes.png`

**İmza tespit karşılaştırması:** `results/figures/detection_results.png`

## 6. Proje Klasör Yapısı

```text
encoder-nop-defense-lab/
├── data/
│   ├── generated/
│   └── original/
├── results/
│   └── figures/
├── src/
├── tests/
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
