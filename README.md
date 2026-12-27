# Risale-i Nur Külliyatı — Türkçe aslı (sayfa sayfa)

Bu depoda Külliyat'ın Türkçe aslı durur: 50 kitap, 10.579 sayfa; metinler kaynaktaki hâliyle, değiştirilmeden saklanır.

**Japonca çeviri** ayrı olarak [`japonca/`](japonca/README.md) klasöründedir (aynı kitap, sayfa ve dosya düzeniyle).

Kaynak: https://risaleoku.com — Envar Neşriyat baskısı. Sayfa numaraları sitedeki (kitaptaki) sayfa numaralarıdır.

- **Büyük kitaplar (01-15):** "Büyük Boy Eserler (2005) — Envar Neşriyat" rafı. Sitenin eski sürümünden
  (`/oku/<kod>/<sayfa>`) çekilmiştir.
- **Küçük kitaplar (16-50):** "Küçük Kitaplar — Envar Neşriyat" rafı (35 kitap). 2026-12-02'de sitenin yeni
  uygulamasından çekilmiştir (`https://risaleoku.com/#reader/<anahtar>/<sayfa>`).

Kitaplar iki klasöre ayrılmıştır: `buyuk_kitaplar/` (01-15) ve `kucuk_kitaplar/` (16-50); `kitaplar.json`'da
`"grup": "buyuk" | "kucuk"` ve `"klasor": "<grup>_kitaplar/<no>_<kod>"`. Klasör numaraları (`sira`) gruptan
bağımsız, kütüphane genelinde sabittir.

## Yapı

```
./
  kitaplar.json          # kitap listesi: kod, ad, grup, klasör, ilk/son sayfa, sayfa sayısı, boş sayfalar
  tum_sayfalar.jsonl     # 50 kitabın tüm sayfaları, her satır bir sayfa (JSON)
  buyuk_kitaplar/        # 01-15 (İman ve Küfür Muvazeneleri ile Muhakemat dahil)
    01_sozler/
      sayfalar/0005.txt  # her sayfa ayrı dosya (4 haneli sayfa no)
      sozler.jsonl       # kitabın sayfaları, satır başına bir sayfa
      sozler_tam.md      # kitabın tamamı tek dosyada, "## Sayfa N" başlıklarıyla
      fihrist.json       # içindekiler: baslik, sayfa, seviye, yol
    ...
  kucuk_kitaplar/        # 16-50 (aynı iç yapı)
    16_ayetkubra/
    ...
```

**Büyük kitaplar** (`buyuk_kitaplar/`)

| No | Kod | Kitap | Sayfalar |
|---|---|---|---|
| 01 | sozler | Sözler | 4–792 |
| 02 | mektubat | Mektubat | 4–524 |
| 03 | lemalar | Lem'alar | 4–450 |
| 04 | sualar | Şuâlar | 4–764 |
| 05 | mesnevi | Mesnevî-i Nuriye | 4–269 |
| 06 | isarat | İşârâtü'l-İ'caz | 4–231 |
| 07 | stgayb | Sikke-i Tasdik-i Gaybî | 4–271 |
| 08 | tarihce | Tarihçe-i Hayat | 4–741 |
| 09 | asamusa | Asâ-yı Mûsa | 3–270 |
| 10 | imankufur | İman ve Küfür Muvazeneleri | 4–268 |
| 11 | barla | Barla Lâhikası | 4–384 |
| 12 | kastamonu | Kastamonu Lâhikası | 4–268 |
| 13 | emirdag1 | Emirdağ Lâhikası 1 | 4–288 |
| 14 | emirdag2 | Emirdağ Lâhikası 2 | 4–247 |
| 15 | muhakemat | Muhakemat | 4–172 |

**Küçük kitaplar** (`kucuk_kitaplar/`)

| No | Kod | Kitap | Sayfalar |
|---|---|---|---|
| 16 | ayetkubra | Âyet-ül Kübra | 3–219 |
| 17 | bcevab | Bediüzzaman Cevap Veriyor | 3–247 |
| 18 | dvan | Divan-ı Harb-i Örfî | 3–82 |
| 19 | elhuccet | Elhüccetüzzehra | 4–156 |
| 20 | e_nezerre | Ene ve Zerre | 4–54 |
| 21 | gencreh | Gençlik Rehberi | 3–272 |
| 22 | haknurlari | Hakikat Nurları | 4–163 |
| 23 | hanimreh | Hanımlar Rehberi | 4–167 |
| 24 | hasir | Haşir Risalesi | 4–153 |
| 25 | hastalar | Hastalar Risalesi | 4–64 |
| 26 | hizmetreh | Hizmet Rehberi | 4–245 |
| 27 | hutbe | Hutbe-i Şamiye | 3–158 |
| 28 | ictihad | İçtihad Risalesi | 4–80 |
| 29 | ihlas | İhlas Risalesi | 4–61 |
| 30 | imanhak | İman Hakikatleri | 4–166 |
| 31 | konferans | Konferans | 4–176 |
| 32 | ksozler | Küçük Sözler | 4–95 |
| 33 | latifnukte | Latif Nükteler | 4–102 |
| 34 | meyve | Meyve Risalesi | 4–169 |
| 35 | miftah | Miftah-ul İman | 4–99 |
| 36 | mirackamer | Mirac ve Şakk-ı Kamer | 2–95 |
| 37 | mirkatsunne | Mirkat-üs Sünnet | 4–222 |
| 38 | munacat | Münâcât | 5–63 |
| 39 | munazarat | Münâzarât | 3–112 |
| 40 | nurcesme | Nur Çeşmesi | 4–244 |
| 41 | nuralemi | Nur Aleminin Bir Anahtarı | 4–64 |
| 42 | nurilkka | Nur'un İlk Kapısı | 4–227 |
| 43 | otuzuc | Otuzüç Pencere | 2–77 |
| 44 | rahmetsefkat | Rahmet ve Şefkat İlaçları | 4–158 |
| 45 | ramazan | Ramazan İktisad Şükür | 4–94 |
| 46 | sunuhat | Sünuhat Tüluhat İşârat | 3–120 |
| 47 | tabiat | Tabiat Risalesi | 2–46 |
| 48 | uhuvvet | Uhuvvet Risalesi | 4–48 |
| 49 | yirmiuc | Yirmi Üçüncü Söz | 4–71 |
| 50 | zuhretunnur | Zühret-ün Nur | 4–208 |

Toplam 10,579 sayfa (büyük kitaplar 5,895 + küçük kitaplar 4,684).

### Küçük kitaplar (16-50) hakkında

- Büyük kitaplarla aynı baskı (Envar Neşriyat) ve aynı sayfa dosyası düzeni: her satır bir paragraf, satır içi
  Arapça ibare ayrı paragraf, meal `[Meali: ...]`, dipnot `{(Haşiye): ...}`.
- Bunlar derleme kitaplardır; metinlerinin çoğu büyük kitaplardaki risalelerle aynıdır
- Sitenin yeni sürümünde bazı ibarelere sonradan meal eklenmiş, bazı meal metinleri değiştirilmiş ve
  "(A.M.)" → "(A.S.M.)" gibi düzeltmeler yapılmıştır; bu yüzden küçük kitap sayfaları, aynı metnin eski
  sürümden çekilmiş büyük kitap sayfalarından bu noktalarda farklı olabilir.
- Baskıdaki boş sayfalar boş dosyadır: Âyet-ül Kübra 6; Elhüccetüzzehra 114; Gençlik Rehberi 6; Meyve Risalesi 119; Münâzarât 4; Sünuhat Tüluhat İşârat 76.

## Sayfa dosyası biçimi (`.txt`)

```
Kitap: Sözler
Sayfa: 332
Bölüm: Yirmidördüncü Söz > BİRİNCİ DAL
Bu sayfada başlayan: Yirmidördüncü Söz | BİRİNCİ DAL
Kaynak: https://risaleoku.com/oku/sozler/332
----------------------------------------
<metin>
```

- **Bölüm**: fihristten gelen, sayfa sonunda geçerli olan başlık yolu.
- Arapça ibareler aynen korunur; sitedeki meali hemen ardından `[Meali: ...]` olarak eklenir.

## JSONL kaydı

```json
{"kitap": "Sözler", "kitap_kodu": "sozler", "sayfa": 332,
 "bolum": "Yirmidördüncü Söz > BİRİNCİ DAL",
 "bu_sayfada_baslayan": ["Yirmidördüncü Söz", "BİRİNCİ DAL"],
 "kaynak": "https://risaleoku.com/oku/sozler/332", "metin": "..."}
```

## Notlar

- Sitede boş olan sayfalar (baskıdaki boş sayfalar) boş dosya olarak duruyor:
  Mesnevî 6; Asâ-yı Mûsa 4, 8, 10, 98; Muhakemat 6, 114.
- Lâhikaların fihristi sitede çok kısa (Kastamonu/Emirdağ'da tek başlık), bu yüzden
  bu kitaplarda "Bölüm" alanı genel kalır.
