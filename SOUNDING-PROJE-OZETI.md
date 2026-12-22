# Sounding: Proje özeti ve devir notu

Bu dosya, başka bir sohbette (Claude ile) yapılan "Sounding" programını anlatır. Amaç: Bu dosyayı okuyan kişi ya da asistan programın ne olduğunu, nasıl yapıldığını, dosyaların nerede durduğunu ve GitHub'a nasıl konacağını baştan sormadan anlayabilsin.

Sahibi: Övünç Şakacı, gemi makine zabiti (chief engineer). Web sitesi: https://saltshell.dev

## 1. Program ne yapıyor

Gemide tank sounding/ullage ölçümünden ROB ve bunker hesabı yapan, tarayıcıda çalışan tek sayfalık bir araç. Sunucu yok, hesap yok, veri hiçbir yere gönderilmiyor.

- Kullanıcı kendi tank kalibrasyon tablolarını yükler. Program tablolara göre şekillenir.
- Tablolar Excel, CSV, PDF ya da tablo fotoğrafından okunur. Taranmış belgeler tarayıcı içinde, internetsiz OCR ile okunur.
- Bir PDF bir tanktır: Bütün sayfalar tek tabloda birleşir, tank adını dosyadan alır.
- Tersane kalibrasyon kitapçıkları (even keel hacim tablosu, trim ve heel düzeltme tabloları) tanınır. Trim sütunları ve list tablosu kendiliğinden kurulur. Gerçek bir gemiye ait 5 taranmış tabloyla test edildi, referans Excel'le 0,2 m³ içinde örtüşüyor.
- Hesap: GOV tablodan trim ve list düzeltmesiyle doğrusal ara değerle bulunur. VCF ASTM 54B'ye göre, GSV = GOV × VCF, WCF = yoğunluk − 0,0011, ağırlık = GSV × WCF.
- Yakıt türü ve ISO 8217 sınıfı tank bazında seçilir. ROB, FUEL OILS / GAS OILS toplamları ve türe göre döküm olarak gösterilir. Overflow tankları ayrı gösterilir.
- Bunker Report: Ordered Quantity'ye göre boş yer kontrolü (%85 / %90), önerilen tank dağıtımı, Ship's Figure, BDN karşılaştırması, transfer sıcaklığı düzeltmesi, karışım sonrası yoğunluk.
- Raporlar: Ölçümler tarihiyle kaydedilir (Noon, Arrival, Departure, Before/After bunker). Önceki rapora göre tüketim ve MT/gün hesaplanır.
- Birden fazla gemi, Türkçe ve İngilizce arayüz, yedek alma ve yükleme, yedek hatırlatıcı.
- Excel çıktısı formüllüdür. Program olmadan da Excel'den devam edilebilir. Tank sayfaları, trim/list ara değeri, VCF 54B ve koşullu renkler Excel içinde çalışır. PDF çıktısı da var.
- Ekran boyutuna göre ölçeklenir, telefonda da kullanılabilir.

## 2. İki sürüm

1. **Online sürüm:** `docs/index.html` ve `docs/lib/` klasörü. GitHub Pages'te https://sounding.saltshell.dev adresinde yayında. Kütüphaneler önce `lib/` klasöründen, bulunamazsa CDN'den (cdn.jsdelivr.net) yüklenir. Yazı tipleri `lib/fonts/` içinden gelir: Sayfa açılırken Google'a ya da başka bir sunucuya istek gitmez. (Kaynak dosyadaki Google Fonts bağlantısını build betiği yayın paketinde yerel dosyalarla değiştirir.)
2. **Offline sürüm:** `docs/Sounding-offline.html`. Tüm kütüphaneler, yazı tipleri ve OCR dil verisi içinde gömülü (yaklaşık 12,4 MB). İnternetsiz, çift tıklayıp açılır. Online sayfada "İnternetsiz sürümü indir" bağlantısı bu dosyayı verir.

## 3. Dosyalar

Kaynak ve yayın aynı depoda durur: https://github.com/ovuncsakaci/sounding (public).

```
src/sounding.html          Tek kaynak dosya (HTML + CSS + JS hepsi içinde)
build/build.py             docs/ klasörünü ve offline dosyayı üretir
package.json               Kütüphane sürümleri
package-lock.json          Kütüphanelerin kesin sürümleri ve özetleri (integrity)
docs/                      GitHub Pages'in sunduğu klasör, build üretir, elle düzenlenmez
  index.html               Uygulamanın kendisi
  lib/                     Kütüphaneler (xlsx, pdfmake, pdf.js, tesseract, OCR dil verisi)
  lib/fonts/               Yazı tipleri (Inter, Space Grotesk), Google Fonts yerine yerel
  Sounding-offline.html    İnternetsiz tek dosya sürüm
  LICENSE, THIRD-PARTY-NOTICES.txt
  CNAME                    Alan adı: sounding.saltshell.dev
  .nojekyll                GitHub Pages'in dosyaları işlemeden sunması için
README.md                  Depo açıklaması (İngilizce)
README.tr.md               Depo açıklaması (Türkçe)
assets/en/, assets/tr/     README ekran görüntüleri (yayına girmez)
tools/                     readme_shots.py görüntüleri docs/ üzerinden yeniden alır
LICENSE                    MIT, Copyright (c) 2026 Övünç Şakacı (build buradan okur)
THIRD-PARTY-NOTICES.txt    Kullanılan açık kaynak kütüphanelerin lisansları (build günceller)
CLAUDE.md                  Asistan için proje haritası ve kurallar
REHBER.md                  Türkçe el kitabı: deneme, build, commit, geri dönme
SOUNDING-PROJE-OZETI.md    Bu dosya
.gitignore                 node_modules/ ve dist/ hariç tutulur
```

Kaynaktan yeniden üretmek için:

```
npm ci --ignore-scripts --omit=optional
python3 build/build.py
```

Build `docs/` klasörünü silip yeniden yazar. Zip (`dist/sounding-github.zip`) ve ara dosyalar `dist/` içinde kalır, git'e girmez. Aynı kaynaktan iki build bayt bayt aynı çıktıyı verir.

Kod değişikliği her zaman `src/sounding.html` içinde yapılır, sonra build çalıştırılır. `docs/` elle düzenlenmez.

## 4. GitHub Pages

- Settings > Pages > Source: "Deploy from a branch", Branch: `main`, klasör: `/docs`.
- Custom domain: `sounding.saltshell.dev`, "Enforce HTTPS" işaretli olmalı. DNS kaydı alan adı sağlayıcısında tutulur, depoda değil.
- `docs/CNAME` dosyası build tarafından yazılır. Silinirse GitHub alan adı ayarını kaybedebilir.
- Adres değiştirilmemeli: Veriler tarayıcıda bu adrese bağlı tutuluyor (bkz. bölüm 5).

## 5. Blog / web sitesi için notlar

- Sitede programa bir sayfa ya da yazı ile bağlantı verilebilir. Program kendi sayfasında açılmalı, siteye iframe ile gömmek yerine bağlantı vermek daha sağlıklı. Dosya indirme ve depolama iframe içinde kısıtlanabiliyor.
- Program verileri tarayıcının IndexedDB'sinde tutuyor ve bu adrese bağlı. Program bir kez yayınlandıktan sonra adresi değiştirilmemeli, yoksa kullanıcılar kayıtlı verilerini yeni adreste görmez (yedek dosyasıyla taşınabilir).
- Blog yazısı için konu başlıkları: Neden yapıldı (gemide Excel tablolarıyla ROB hesabı zahmetli ve hataya açık), internetsiz çalışması, tersane tablosunu taramadan okuması, Excel çıktısının tek başına çalışması, verinin cihazdan çıkmaması.
- Programın altında tek satır imza var: "Hazırlayan: Övünç Şakacı · saltshell.dev". Excel ve PDF raporlarının içinde reklam yok, bu bilinçli bir karar.

## 6. Yazım ve dil kuralları (sahibinin istekleri)

Bu kurallar README, commit mesajları, blog yazıları ve arayüz metinleri için geçerli:

- Yapay zekâ kalıpları kullanılmayacak: Uzun tire (—) ile cümle bağlama, ok işaretleri, abartılı pazarlama dili, "sadece X değil, aynı zamanda Y" gibi kalıplar yok. Metin bir insanın elinden çıkmış gibi sade olmalı.
- Denizcilik terimleri Türkçeleştirilmez, literatürdeki gibi kalır: Ordered Quantity, BDN, Ship's Figure, Workflow, ROB, GOV, GSV, VCF, WCF, ullage, sounding, trim, list, overflow, settling, bunker. ("Sipariş edilen miktar" ya da "akış" denmez.)
- İki noktadan sonra büyük harfle başlanır. Örnek: "Uygun: Tüm tanklar %85'in altında kalıyor."
- "Taşma" yerine "overflow" kullanılır.

## 7. Teknik ayrıntılar (geliştirme yapılacaksa)

- **Yapı:** Tek HTML dosyası, framework yok, saf JavaScript. Kütüphaneler ihtiyaç anında yükleniyor (Excel yazma için xlsx-js-style 1.2.0, PDF için pdfmake 0.2.7, PDF okuma için pdfjs-dist 3.11.174, OCR için tesseract.js 5.1.1 ve İngilizce dil verisi).
- **Saf fonksiyonlar:** Kaynakta `/*PURE*/` ile `/*END*/` arasındaki blok DOM'a bağlı değil. Node ile test edilebilir: tablo okuma, ara değer, VCF 54B, PDF tablo çıkarma, OCR temizleme, tersane tablosu okuyucu (`yParse`, `yBuild`).
- **Veri:** IndexedDB (veritabanı `sounding`, tablo `kv`, anahtar `db`). Açılmazsa localStorage'a düşer. Yapı: `{ships:[...], cur, lang, ...}`. Her gemi kendi tanklarını, ölçümünü, raporlarını ve bunker bilgisini tutar.
- **Dil:** Arayüz metinleri Türkçe yazılır. `EN` sözlüğü Türkçe metni anahtar olarak kullanır. HTML'de `data-t`, `data-th` (HTML içeren), `data-tp` (placeholder) nitelikleri var. Yeni metin eklenince `EN` sözlüğüne İngilizcesi de eklenmeli.
- **Trim işareti:** Programda kıça trim eksi (−) girilir. Tersane tablolarında kıça trim artı (+) olduğu için okuyucu varsayılan olarak işareti çeviriyor, kontrol ekranında değiştirilebiliyor.
- **List işareti:** İskele −, sancak +.
- **Offline OCR:** Tesseract işçi dosyası ile çekirdek tek bir blob worker içinde birleştiriliyor, dil verisi base64 metin dosyası olarak (`lib/eng.traineddata.b64.txt`) tutuluyor. `build.py` bunları offline dosyaya gömüyor.

## 8. Durum

- Program tamamlandı ve test edildi: Hesaplar referans Excel'le örtüşüyor, Excel çıktısı LibreOffice'te yeniden hesaplanınca aynı sonucu veriyor, offline dosya internet kapalıyken çalışıyor.
- Program https://sounding.saltshell.dev adresinde yayında. Kaynak dosyalar da aynı depoda, yayın `docs/` klasöründen yapılıyor.
