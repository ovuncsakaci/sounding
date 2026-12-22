[English](README.md) · Türkçe

# Sounding

https://sounding.saltshell.dev

Gemide ROB ve bunker hesabını hızlı ve hatasız yapmak için hazırladığım,
tarayıcıda çalışan bir araç. Kendi tank kalibrasyon tablolarınızı
yüklüyorsunuz, ullage/sounding, sıcaklık ve yoğunluğu giriyorsunuz; GOV,
VCF (ASTM 54B), GSV ve ağırlık hesaplanıyor.

## Nasıl kullanılır

1. **Tabloları yükleyin.** Tank tabloları sekmesinde Excel, CSV ya da PDF dosyasını veya tablo fotoğrafını seçin.
2. **Ölçümleri girin.** Ölçüm sekmesinde her tank için ullage ya da sounding, sıcaklık ve yoğunluğu, bir de trimi girin.
3. **Kaydedin ve raporlayın.** Ölçümü rapor olarak kaydedin, Excel ya da PDF olarak alın.

## Ana ekran

Grup bazında ROB, yakıt türü ve sınıfına göre döküm, her tank için GOV, VCF,
GSV ve ağırlık. Overflow tankları ayrı gösteriliyor.

![Sounding ana ekranı, örnek tanklarla](assets/tr/main.png)

## Tank tablolarını yüklemek

Excel, CSV, PDF ve fotoğraf okunuyor; taranmış tersane kitapçıkları da trim ve
heel düzeltme tablolarıyla birlikte tanınıyor.

Her tank için ayrı bir PDF kullanın. PDF'in bütün sayfaları tek tabloda
birleştiriliyor ve tank adını dosyadan alıyor. Bu yüzden dosyaya tankın adını
verin, örneğin `FO 3S.pdf`. Bir PDF'te birkaç tank varsa önce ayırın. Tablo eklenmeden önce kontrol
sonucuyla birlikte gösteriliyor, gerekirse adı, grubu ve birimi
düzeltebiliyorsunuz.

![Örnek bir PDF tablonun kontrol ekranı](assets/tr/import.png)

Taramadan okunan bir değer, sırası bozulmadan tek rakamla yanlış olabilir. Hacim
adımı çevresindeki satırlara uymayan satırlar turuncu işaretleniyor: Kağıt
tabloyla karşılaştırın.

Uzun bir taramayı okumak zaman alıyor. Çubuk bütün dosyanın ilerlemesini
gösteriyor, İptal düğmesi hiçbir şey eklemeden okumayı durduruyor.

![15 sayfanın 6.'sı okunurken ilerleme çubuğu](assets/tr/import-progress.png)

Uydurma değerlerle hazırlanmış 15 sayfalık tek tanklık tarama, bu kuraldan önce
ve şimdi:

![Önce: Tek tank, adını sayfa başlıklarından alan birkaç tanka bölünüyordu](assets/tr/import-before.png)

![Şimdi: Adını dosyadan alan tek tank](assets/tr/import-after.png)

## Bunker

Ordered Quantity'yi girince %85 ve %90'a kadar boş yer hesaplanıyor ve tanklara
önerilen dağıtım çıkıyor. Bunker sonrası Ship's Figure ile BDN karşılaştırılıyor.

![150 MT için boş yer kontrolü ve önerilen dağıtım](assets/tr/bunker.png)

## Raporlar

Ölçümler tarih ve türüyle kaydediliyor (Noon, Arrival, Departure, Before bunker,
After bunker). Her raporda önceki rapora göre tüketim ve MT/gün görünüyor.

![Tüketimiyle birlikte iki noon raporu](assets/tr/reports.png)

## Excel çıktısı

Excel dosyası formüllü: Ara değer, VCF 54B ve toplamlar program olmadan Excel'de
çalışıyor. Aşağıda ROB sayfasının LibreOffice'te hesaplanmış hali var.

![Excel çıktısının ROB sayfası](assets/tr/excel.png)

## Telefonda

Sayfa dar ekrana uyuyor, telefonda da kullanılabiliyor.

<img src="assets/tr/phone.png" width="390" alt="Telefonda ana ekran">

## Veriler tarayıcıda kalır

Veriler sadece kullandığınız tarayıcıda tutuluyor, hiçbir sunucuya
gönderilmiyor. Bilgisayar değiştirirken "Yedek al" ile aldığınız dosyayı yeni
bilgisayarda yükleyin.

## İnternetsiz sürüm

İnternet olmayan yerlerde Tank tabloları sayfasındaki "İnternetsiz sürümü indir"
bağlantısından tek dosyalık sürümü indirip bilgisayarda açabilirsiniz. Kurulum
gerekmiyor.

## Lisans

MIT, bkz. LICENSE. Kullanılan açık kaynak kütüphaneler ve lisansları
THIRD-PARTY-NOTICES.txt dosyasında: SheetJS (xlsx-js-style), pdfmake, PDF.js,
Tesseract.js, Inter ve Space Grotesk yazı tipleri.

Övünç Şakacı · https://saltshell.dev
