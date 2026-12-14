# Sounding

Gemide ROB ve bunker hesabını hızlı ve hatasız yapmak için hazırladığım bir araç.
Kendi tank kalibrasyon tablolarınızı yüklüyorsunuz, ullage/sounding, sıcaklık ve
yoğunluğu giriyorsunuz; GOV, VCF (ASTM 54B), GSV ve ağırlık hesaplanıyor.

İnternet olmayan yerlerde sayfadaki "İnternetsiz sürümü indir" bağlantısından tek
dosyalık sürümü indirip bilgisayarda açabilirsiniz. Kurulum gerekmiyor.

## Neler yapıyor

- Tablolar Excel, CSV, PDF ya da tablo fotoğrafından okunuyor
- Tersane kalibrasyon kitapçıkları (even keel, trim ve heel düzeltme tabloları) taramadan tanınıyor
- Trim ve list düzeltmesi, ara değerler için doğrusal interpolasyon
- Yakıt türü ve sınıfına göre ROB dökümü
- Bunker öncesi boş yer kontrolü, alınan miktar, BDN karşılaştırması
- Excel çıktısı formüllü; program olmadan da Excel'den devam edilebiliyor
- Birden fazla gemi, kayıtlı raporlar, Türkçe ve İngilizce

Veriler sadece kullandığınız tarayıcıda tutuluyor, hiçbir sunucuya gönderilmiyor.
Bilgisayar değiştirirken "Yedek al" ile aldığınız dosyayı yeni bilgisayarda yükleyin.

## English

Browser-based tank sounding and bunker calculation tool. Load your own calibration
tables, enter ullage/sounding, temperature and density, and get GOV, VCF 54B, GSV
and weight. Works offline as a single HTML file. Data never leaves your browser.

## Lisans

MIT, bkz. LICENSE. Kullanılan açık kaynak kütüphaneler ve lisansları
THIRD-PARTY-NOTICES.txt dosyasında: SheetJS (xlsx-js-style), pdfmake, PDF.js,
Tesseract.js, Inter ve Space Grotesk yazı tipleri.

Övünç Şakacı · https://saltshell.dev
