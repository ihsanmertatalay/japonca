export const meta = {
  name: 'fihrist-basliklari',
  description: 'İçindekiler tablosunda kalan başlıkları Japoncaya çevirir ve kontrol eder',
  phases: [{ title: 'Çeviri' }, { title: 'Kontrol' }],
}
const K = '/home/user/japonca'
const S = { type: 'object', required: ['yazilan', 'sorun'], properties: { yazilan: { type: 'integer' }, sorun: { type: 'string' } } }
const O = { model: args.model, effort: 'xhigh', schema: S }
const ortak = `Risale-i Nur külliyatının Japonca çevirisinde, içindekiler (fihrist) tablolarında çevrilmemiş kalan başlıklar var.
İş listesi: ${K}/japonca/calisma/baslik_is.json (her kayıt: anahtar "kod|sayfa|başlık", kitap, üst başlıklar, aynı başlığın başka kitaplardaki çevirisi, Türkçe bağlam, Japonca sayfa dosyasının yolu — yol ${K} köküne göredir).
Kurallar: üslup ve terimler ${K}/japonca/CEVIRI_KILAVUZU.md ve ${K}/japonca/terimler.tsv (tamamını okuma, grep ile ara) esas alınır.
- Başlık, Japonca sayfa metninde (gerekirse önceki/sonraki sayfada) nasıl çevrilmişse AYNEN o ifade kullanılır (paragraf içi başlıklarda da: ör. metinde 「第一の要点」 ise başlık da o). Metinde bulunamazsa üst başlıklara ve aynı türden kardeş başlıklara uygun, tutarlı bir başlık yazılır.
- "@" işaretinden sonrası site arama çıpasıdır, çevrilmez. Kaynaktaki bariz dizgi hataları (ör. "desrtir") düzgün anlaşılır.
- "1.Mertebe@…" türünden sıra başlıkları 「第一の段階」 gibi yazılır (sayfa metnindeki terimle aynı).
- Başlık sonunda 。 veya ： olmaz; başlık kısa ve asıl manaya sadıktır.`
phase('Çeviri')
const a = await agent(`${ortak}
Bütün kayıtları çevir ve ${K}/japonca/calisma/fihrist_ja.json dosyasına {"anahtar": "Japonca başlık", …} biçiminde yaz (UTF-8, ensure_ascii=False, indent=1; iş listesindeki bütün anahtarlar, birebir). Bitince betikle anahtarların eksiksiz olduğunu ve değerlerde Türkçe/Latin metin kalmadığını doğrula. Başka dosyayı değiştirme. yazilan: kayıt sayısı; sorun: kararsız kaldığın yerler (kısa).`, { ...O, label: 'başlık çevirisi', phase: 'Çeviri' })
phase('Kontrol')
const b = await agent(`${ortak}
Bir başka çevirmen ${K}/japonca/calisma/fihrist_ja.json dosyasını yazdı. Her kaydı Türkçe bağlam ve Japonca sayfa metniyle karşılaştır; metindeki ifadeyle uyuşmayan, manası yanlış veya kardeş başlıklarla tutarsız olanları dosyada doğrudan düzelt. Başka dosyayı değiştirme. Çevirmenin notu: ${a ? a.sorun : ''}
yazilan: düzelttiğin kayıt sayısı; sorun: kalan sorun (yoksa boş).`, { ...O, label: 'başlık kontrolü', phase: 'Kontrol' })
return { a, b }
