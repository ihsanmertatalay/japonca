export const meta = {
  name: 'bagimsiz-denetim',
  description: 'Bitmiş çeviriden rastgele sayfaları aslıyla karşılaştırıp gerçek hataları bildirir',
  phases: [{ title: 'Denetim' }],
}
const K = '/home/user/japonca/japonca'
const S = { type: 'object', required: ['okunan_birim', 'puan', 'genel', 'bulgular'], properties: {
  okunan_birim: { type: 'integer' }, puan: { type: 'integer', description: 'genel kalite 1-10' }, genel: { type: 'string', description: 'iki-üç cümle' },
  bulgular: { type: 'array', items: { type: 'object', required: ['id', 'onem', 'sorun', 'eski', 'yeni'], properties: {
    id: { type: 'string', description: 'köşeli parantezdeki birim kimliği (kod:00000)' }, onem: { type: 'string', enum: ['agir', 'orta', 'hafif'] }, sorun: { type: 'string' },
    eski: { type: 'string', description: 'Japonca metinden AYNEN alınmış, o birimde bir kere geçen parça' }, yeni: { type: 'string', description: 'eski yerine konacak metin' } } } } } }
const r = await parallel(args.dosyalar.map(d => () => agent(`Sen Risale-i Nur'a, Osmanlıcaya, Arapçaya ve İslâm akaidine vâkıf, anadil seviyesinde Japonca bilen bağımsız bir denetçisin. Bu çeviriyi sen yapmadın; yayından önceki son denetim sende.
Önce ${K}/CEVIRI_KILAVUZU.md kılavuzunu oku (üslup, akide, biçim kuralları). Sonra ${K}/calisma/denetim/${d}.txt dosyasının TAMAMINI oku (parça parça okuyabilirsin): her birimde [kimlik], TR (asıl) ve JA (çeviri) vardır.
Her birimi cümle cümle karşılaştır. Aradığın: atlanan veya eklenen mana; yanlış anlaşılmış Osmanlıca/Arapça; ters çevrilmiş mantık, yanlış özne; akide ve edep hatası; yanlış âyet/hadis manası veya yanlış sure adı; Japoncada dilbilgisi bozukluğu, yanlış kanji, anlaşılmaz cümle; yan yana birimler arasında üslup/terim kopukluğu.
- "agir": mana veya akide yanlış; "orta": mana eksik/bulanık ya da Japonca belirgin biçimde bozuk; "hafif": küçük pürüz (yalnız açıkça iyileştiren birkaçını yaz).
- Zevk farkını, kılavuzun belirlediği tercihleri (ör. 御言葉, 給う, かれ, 常体) ve ⟦P#⟧ işaretlerini bulgu yapma. [Meali: …] site ekidir, yanlış olabilir; Arapça esastır. Emin olmadığın şeyi terimler için ${K}/terimler.tsv içinde grep ile kontrol et.
- Her bulguda "eski" metin JA'da harfi harfine geçmeli ve "yeni" onun yerine konunca cümle düzgün olmalı.
Hiç dosya değiştirme, git kullanma.`, { label: 'denetim ' + d, phase: 'Denetim', schema: S, model: args.model, effort: 'xhigh' })))
return args.dosyalar.map((d, i) => ({ d, ...(r[i] || { hata: true }) }))
