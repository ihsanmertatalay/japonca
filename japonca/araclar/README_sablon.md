# 『リサーレイ・ヌール（光の論考）』全集 — 日本語訳

ベディウッザマン・サイード・ヌルスィー（1877頃–1960）著。トルコ語（オスマン語）原典、エンヴァール出版版の全50冊、{SAYFA}ページの日本語訳です（約{HARF}字）。

> この訳文はAIによって作成されたものです。原文との照合も、訳文の全体にわたってAIが行いました。イスラーム学者および日本語を母語とする専門家による校閲は、まだ経ていません。

## お読みになる前に

- **[用語集](用語集.md)** に、訳文に繰り返し現れるイスラームの語と、訳文の約束事をまとめました。初めての方は、まずこちらをご覧ください。
- 「アッラー」は、唯一にして並び立つもののない御方の固有の御名であり、「神」に置き換えていません。「神」は「アッラーのほかに神はなし」のように、崇拝の対象一般を指す場合にのみ用います。
- クルアーンの御言葉、ハディース、祈願のアラビア語は、原文のまま載せ、その意味を［　］のうちに添えました。訳文はその意味の一端を伝えるものであり、クルアーンそのものはアラビア語の原文のみを指します。（雌牛章2:60）は第2章60節を表します。
- 〔原注：…〕は原書の注、［訳注：…］は訳者の注です。
- 初めて読まれる方には、[『小さな言葉』](kucuk_kitaplar/32_ksozler/ksozler_tam.md)、[『病者の論考』](kucuk_kitaplar/25_hastalar/hastalar_tam.md)、[『第二十三の言葉』](kucuk_kitaplar/49_yirmiuc/yirmiuc_tam.md)、[『自然の論考』](kucuk_kitaplar/47_tabiat/tabiat_tam.md) がよい入口となります。

## 大きな書（01–15）

{BUYUK}

## 小さな書（16–50）

小さな書は、主として大きな書のなかの論考を一冊にまとめたものです。同じ文章は、全集を通じて同じ訳文になっています。

{KUCUK}

各書のフォルダーには、全文（`*_tam.md`）、ページごとの文章（`sayfalar/0005.txt` など）、データ（`*.jsonl`）、目次（`fihrist.json`）があります。ページ番号は原書のページ番号と一致します。

---

# Türkçe açıklama

Bu klasör, depodaki Türkçe aslın (50 kitap, {SAYFA} sayfa) Japonca çevirisidir; asıl dosyalar değiştirilmemiştir. Çeviri yapay zekâ ile yapılmış, aslıyla baştan sona karşılaştırılmıştır; İslâmî ilimlere vâkıf bir uzmanın ve anadili Japonca olan bir redaktörün kontrolünden henüz geçmemiştir.

## Çeviri esasları

- **Sadeleştirme yok:** Metin özetlenmez, kısaltılmaz; terkip ve tekrarların manası korunur.
- **Akide ve edep:** Allah lafzı アッラー'dır; 神 yalnız "ilâh" manasında kullanılır. Cenab-ı Hak için saygı kipi (給う) ve zamir olarak かれ; peygamberler, sahabeler ve büyük zatlar için dualar (salavat, selâm, radıyallahü anh) metindeki yerlerinde korunmuştur.
- **Terimler** İslâmî Japonca literatüre dayanır (唯一性の信仰, 復活, 至誠, 預言者…) ve bütün külliyatta tek sözlüğe bağlıdır: `terimler.tsv`. Ayrıntılı kurallar: `CEVIRI_KILAVUZU.md`.
- **Arapça ve Farsça ibareler** aslıyla durur, manası ［ ］ içinde verilir. Kaynak sitedeki `[Meali: …]` ekleri müellifin sözü değildir ve bazıları yanlış yere konmuştur; bu yüzden çeviride Arapça asıl esas alınmıştır.
- **Üslup:** Üstad'ın metinleri vakur yazı diliyle, talebelerin mektupları ve müdafaaları saygı diliyle verilmiştir.

## Yöntem

1. Sayfa kırıkları birleştirilip metin paragraflara ayrıldı. Birden çok kitapta geçen paragraflar **bir kere çevrildi**, diğer kitaplara aynen yapıştırıldı; küçük farklar ayrıca işlendi.
2. Her parça bir çevirmen tarafından çevrildi, ikinci bir editör tarafından aslıyla cümle cümle karşılaştırılıp düzeltildi.
3. Çeviri asıl sayfa numaralarına göre dağıtıldı. Bir cümle iki sayfaya bölünüyorsa Japonca söz dizimi yüzünden sınır birkaç kelime kayabilir.

## Klasör düzeni

- `buyuk_kitaplar/`, `kucuk_kitaplar/`: kaynakla aynı yapı (`sayfalar/*.txt`, `<kod>.jsonl`, `<kod>_tam.md`, `fihrist.json`)
- `kitaplar.json`, `tum_sayfalar.jsonl`: kitap listesi ve bütün sayfalar tek dosyada
- `用語集.md`: Japon okur için terimler
- `calisma/`: paragraf düzeyinde çeviri verisi (`ceviri/` ilk çeviri, `duzeltme/` editör düzeltmeleri; ikincisi önceliklidir)
- `araclar/`: `derle.py` kitapları bu veriden yeniden üretir, `topla.py` toplu dosyaları ve bu sayfayı yazar, `dogrula.py`, `denetle.py`, `tutarlilik.py` denetler

Bir yeri düzeltmek için `calisma/duzeltme/` içindeki ilgili paragrafı değiştirip `derle.py` ve `topla.py` çalıştırmak yeterlidir; düzeltme o paragrafın geçtiği bütün kitaplara yansır.
