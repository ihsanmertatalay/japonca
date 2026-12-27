export const meta = {
  name: 'risale-ceviri',
  description: 'Risale-i Nur parçalarını Japoncaya çevirir ve her parçayı gözden geçirir',
  phases: [
    { title: 'Çeviri', detail: 'parça başına bir çevirmen' },
    { title: 'Kontrol', detail: 'parça başına bir gözden geçiren' },
  ],
}
const D = '/home/user/japonca/japonca'
const MODEL = args.model, EFFORT = args.effort || 'xhigh'
const liste = args.parcalar
const TERIM = { type: 'array', description: 'terimler.tsv listesinde bulunmayan, bu parçada karşılık verdiğin yeni özel adlar ve önemli terimler (en fazla 25)', items: { type: 'object', properties: { tr: { type: 'string' }, ja: { type: 'string' } }, required: ['tr', 'ja'] } }
const S1 = { type: 'object', properties: { durum: { type: 'string', enum: ['tamam', 'sorunlu'] }, not: { type: 'string', description: 'tek-iki cümle' }, yeni_terimler: TERIM }, required: ['durum', 'not', 'yeni_terimler'] }
const S2 = { type: 'object', properties: { durum: { type: 'string', enum: ['tamam', 'sorunlu'] }, duzeltilen_birim: { type: 'integer' }, puan: { type: 'integer', description: 'düzeltmeden önceki çevirinin kalitesi 1-10' }, onemli_hatalar: { type: 'array', items: { type: 'string' }, description: 'bulup düzelttiğin mana/akide/atlama hataları, kısa (en fazla 8)' }, terim_onerileri: TERIM }, required: ['durum', 'duzeltilen_birim', 'puan', 'onemli_hatalar', 'terim_onerileri'] }

const cevir = p => `Sen Osmanlıca-Türkçe dinî-edebî metinlerde ve Japonca İslâm literatüründe derin tecrübeli, anadili seviyesinde Japonca yazan profesyonel bir edebî çevirmensin. Görev: Bediüzzaman Said Nursî'nin Risale-i Nur külliyatından bir parçayı Türkçeden Japoncaya, yayınlanacak kalitede çevirmek.

1. Önce ${D}/CEVIRI_KILAVUZU.md dosyasını baştan sona oku; bağlayıcıdır. (terimler.tsv dosyasını OKUMA; gerekli terimler parça dosyasının başında zaten verilmiştir.)
2. Sonra ${D}/calisma/parcalar/${p}.txt parçasını oku (uzunsa tamamını, gerekirse iki okumada). İçinde bağlayıcı terim listesi, önceki/sonraki bağlam ve "@@ no" ile numaralı birimler vardır.
3. Bütün "@@" birimlerini çevirip ${D}/calisma/ceviri/${p}.txt dosyasına yaz. Biçim: her birim için bir satırda "@@ no" (köşeli etiketsiz), altında Japonca çeviri; birimler arasında boş satır. Başka hiçbir şey yazma. "==" ile başlayan birimleri (tekrar / sonra çevrilecek / bağlam) çevirme; yalnız akışı ve üslubu anlamak içindir.
   - ⟦A#: …⟧ yerine yalnız ⟦A#⟧; ⟦P#⟧ işaretleri aynen.
   - Bir birimin altında "~~ BENZER id" varsa o metin daha önce çevrilmiştir: aynı olan kısımlarda mevcut çeviriyi KELİMESİ KELİMESİNE koru, yalnız kaynaktaki farkı işle. Metin tamamen aynı veya küçük farklıysa çeviri yerine yönerge yazabilirsin: ilk satır "%KOPYA id [id2 …]", ardından gerekirse satır satır "%DEGISTIR eski ⇒ yeni" (eski, mevcut çeviride aynen geçmeli). Bu bloklarda kaynak farkları kelime kelime listelenmiştir; ⟨Arapça⟩ mevcut çevirideki Arapça ibarenin yeridir, yönergelerde ona dokunma; yeni metni tam yazacaksan ⟦A#⟧ kullan.
4. Mana tam muhafaza edilecek: hiçbir cümle, sıfat, terkip atlanmaz, özetlenmez, sadeleştirilmez. Osmanlıca kelimenin o bağlamdaki gerçek manasını düşün (ör. "belki" çoğu kez "bilakis/hattâ", "zahir", "hâdise", "nazar", "vücud", "hayret" vb.). Japonca doğal, vakur, okunur olsun. İslâm akidesine aykırı çağrışım olmasın.
5. Yazdıktan sonra çevirini kaynakla birim birim karşılaştırıp eksik/yanlış/tutuk yerleri düzelt; ardından çalıştır: python3 ${D}/araclar/dogrula.py ${p}  — TAMAM diyene kadar hataları gider (UYARI'ları da gözden geçir).
Yalnız kendi çeviri dosyanı yaz; başka dosyaya dokunma, git kullanma. Sonucu yapılandırılmış olarak bildir.`

const kontrol = p => `Sen Risale-i Nur'a, Osmanlıcaya, Arapçaya ve İslâm akaidine vâkıf, Japoncası anadil seviyesinde kıdemli bir çeviri editörüsün. Başka bir çevirmenin Türkçe→Japonca çevirisini yayından önce denetleyip düzelteceksin.

1. ${D}/CEVIRI_KILAVUZU.md dosyasını oku (bağlayıcı; terimler.tsv'yi okuma, ilgili terimler parça dosyasındadır).
2. Kaynağı oku: ${D}/calisma/parcalar/${p}.txt . Çeviriyi oku: ${D}/calisma/ceviri/${p}.txt .
3. HER birimi cümle cümle kaynakla karşılaştır. Aradıkların: (a) atlanan/özetlenen cümle, sıfat, kayıt; (b) yanlış anlaşılmış Osmanlıca kelime, ters çevrilmiş mantık, yanlış özne/gönderme; (c) akide ve edep hataları (アッラー yerine 神, かれ/御方 kuralı, dua ibareleri, âyet/hadis manası, yanlış eşleşmiş meale uyulması); (d) terim listesine aykırılık ve parça içi tutarsızlık; (e) Japoncada çeviri kokan, tutuk, anlaşılmaz veya dilbilgisi bozuk cümle; yanlış kanji; 常体/敬体 karışıklığı; (f) biçim işaretleri.
4. Düzeltilmesi gereken birimlerin TAM yeni metnini ${D}/calisma/duzeltme/${p}.txt dosyasına aynı biçimde yaz ("@@ no" + düzeltilmiş çevirinin tamamı; yalnız değişen birimler). İyi olan yere dokunma; keyfî üslup değişikliği yapma. "%KOPYA/%DEGISTIR" yönergeli birimler geçerlidir; gerekirse düzelt. Hiç düzeltme gerekmiyorsa dosya oluşturma.
5. Çalıştır: python3 ${D}/araclar/dogrula.py ${p}  — TAMAM olmalı; değilse düzeltme dosyanda gider.
Çeviri dosyasının kendisini ve başka dosyaları değiştirme, git kullanma. Sonucu yapılandırılmış olarak bildir.`

const sonuc = await pipeline(liste,
  async p => {
    let r = await agent(cevir(p), { label: 'çeviri ' + p, phase: 'Çeviri', schema: S1, model: MODEL, effort: EFFORT })
    if (!r) r = await agent(cevir(p) + '\n(Not: önceki deneme yarım kalmış olabilir; çeviri dosyası varsa oku, eksik birimleri tamamla.)', { label: 'çeviri* ' + p, phase: 'Çeviri', schema: S1, model: MODEL, effort: EFFORT })
    if (!r) throw new Error('çeviri başarısız ' + p)
    return r
  },
  async (r, p) => {
    const k = await agent(kontrol(p), { label: 'kontrol ' + p, phase: 'Kontrol', schema: S2, model: MODEL, effort: EFFORT })
    return { p, ceviri: r, kontrol: k }
  }
)
const eksik = liste.filter((p, i) => !sonuc[i] || !sonuc[i].kontrol)
if (eksik.length) log('Tamamlanmayan: ' + eksik.join(', '))
return { tamam: sonuc.filter(Boolean).length, eksik, puanlar: sonuc.filter(Boolean).map(x => [x.p, x.kontrol && x.kontrol.puan, x.kontrol && x.kontrol.duzeltilen_birim]) }
