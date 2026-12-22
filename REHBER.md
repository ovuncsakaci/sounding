# Sounding el kitabı

Bu dosya benim için: Programı bilgisayarda açmak, değiştirmek, yayınlamak ve bir
şey bozulursa geri dönmek. Komutlar depo klasöründe çalıştırılır:

```
cd ~/Projects/sounding
```

## Klasörler

- `src/sounding.html`: Programın kendisi. Değişiklik sadece burada yapılır.
- `docs/`: Sitede yayında olan hali. Build üretir, elle dokunulmaz.
- `build/build.py`: `src/` ve kütüphanelerden `docs/` klasörünü üretir.
- `node_modules/`: İndirilen kütüphaneler. Git'e girmez.
- `dist/`: Build'in ara dosyaları ve zip. Git'e girmez.

## 1. Kütüphaneleri kurmak (bir kez)

`node_modules/` klasörü yoksa:

```
npm ci --ignore-scripts --omit=optional
```

- `npm ci`: `package-lock.json` dosyasındaki sürümleri birebir kurar, hiçbir
  sürümü değiştirmez.
- `--ignore-scripts`: Paketlerin kurulum betiklerini çalıştırmaz. Bize gerekmiyor,
  daha güvenli.
- `--omit=optional`: İsteğe bağlı paketleri (pdf.js'in `canvas` paketi) indirmez.

`node_modules/` yaklaşık 120 MB yer kaplar. İlk kurulumdan sonra paketler npm önbelleğinden gelir.
`npm install` ve `npm audit fix --force` kullanılmaz, sürümleri değiştirir.

## 2. Bilgisayarda açıp denemek

```
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Tarayıcıda http://127.0.0.1:8000 adresini aç. Kapatmak için terminalde Ctrl+C.

Not: Kayıtlar tarayıcıda adrese bağlı tutulur. Burada girdiğin tanklar
sounding.saltshell.dev'deki kayıtlarla karışmaz.

Offline sürümü denemek için `docs/Sounding-offline.html` dosyasına çift tıkla
ya da internet kapalıyken aç.

## 3. Değişiklik yapmak

1. `src/sounding.html` dosyasını düzenle.
2. Build al:

   ```
   npm run build
   ```

   Çıktı şuna benzer:

   ```
   offline MB 12.41  online lib MB 12.05
   docs/ written: 26 files
   zip MB 12.53
   ```

3. Ne değiştiğine bak:

   ```
   git status
   git diff src/sounding.html
   ```

   Normalde `src/sounding.html`, `docs/index.html` ve
   `docs/Sounding-offline.html` değişmiş görünür.

4. Bölüm 2'deki gibi aç ve dene.

## 4. Commit ve push

```
git add src docs
git commit -m "Fix trim sign on review screen"
git push
```

- Commit mesajı İngilizce, kısa ve ne yapıldığını söyler.
- `src/` ile `docs/` her zaman aynı commit'te gider.
- Push'tan bir iki dakika sonra site güncellenir. Durumu GitHub'da deponun
  Actions sekmesinde "pages build and deployment" satırında görebilirsin.

## 5. Bir şey bozulursa

**Henüz commit atmadıysan**, değişikliği çöpe at ve docs/'u yeniden üret:

```
git restore src/sounding.html
npm run build
git status
```

`git status` temiz görünmeli.

**Commit attıysan ama push etmediysen**, son commit'i geri al, değişiklikler
dosyalarda kalır:

```
git reset --soft HEAD~1
```

**Push ettiysen**, son commit'i tersine çeviren yeni bir commit at ve gönder:

```
git log --oneline -5
git revert --no-edit HEAD
git push
```

`git revert` geçmişi silmez, üstüne düzeltme ekler. Yayındaki bir depoda güvenli
olan yol budur. `git push --force` kullanılmaz.

**Build hata verirse**, önce kütüphaneleri baştan kur:

```
rm -rf node_modules
npm ci --ignore-scripts --omit=optional
npm run build
```

## 6. Kontroller

- Güvenlik raporu (sadece oku, düzeltme komutu çalıştırma):

  ```
  npm audit
  ```

- Yayın sayfasında dış adres var mı:

  ```
  grep -o -E "https?://[a-zA-Z0-9.-]+" docs/index.html | sort -u
  ```

  Sadece `cdn.jsdelivr.net` (kütüphane `lib/` içinde bulunamazsa yedek) ve
  `saltshell.dev` (alt satırdaki imza) çıkmalı.

## 7. README görüntülerini yeniden almak

Arayüz değiştiyse README'deki görüntüleri yenile. Önce build al, sonra:

```
npm run build
python3 tools/readme_shots.py
git status
```

- Betik `docs/` klasörünü geçici bir klasöre kopyalar, Firefox'u görünmez
  modda ve boş bir profille açar, programı bir kullanıcı gibi kullanır ve
  görüntüleri `assets/en/` ile `assets/tr/` içine yazar. Yaklaşık yarım dakika
  sürer.
- Senin tarayıcı kayıtlarına ve LibreOffice ayarlarına dokunmaz. Görüntülerde
  sadece programın kendi örnekleri ve uydurma "SAMPLE FO 3S" tablosu olur.
- Örnek PDF ve Excel dosyaları geçici klasörde kalır, betik bitince silinir.
- Gerekenler: Firefox, LibreOffice (`soffice`) ve `pdftoppm` (poppler).
- Bittikten sonra görüntülere bak, sonra `assets/` ile commit at.
- PDF yüklemenin önce/sonra görüntülerini `python3 tools/import_shots.py` çeker.
  15 sayfalık uydurma bir tarama üretir, eski sürümü git'ten alır. Gerçek tablo
  kullanmaz. Yaklaşık bir dakika sürer.
