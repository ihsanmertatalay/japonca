export const meta = {
  name: 'yapistirma-farklari',
  description: 'Tekrar eden paragraflardaki küçük asıl metin farklarının Japoncaya etkisini denetler',
  phases: [{ title: 'Fark denetimi' }],
}
const K = '/home/user/japonca/japonca'
const S = { type: 'object', required: ['incelenen', 'degisecek'], properties: { incelenen: { type: 'integer', description: 'incelenen iş sayısı' },
  degisecek: { type: 'array', items: { type: 'object', required: ['no', 'neden', 'degistir'], properties: { no: { type: 'integer', description: '# numarası' }, neden: { type: 'string', description: 'kısa' },
    degistir: { type: 'array', items: { type: 'object', required: ['eski', 'yeni'], properties: { eski: { type: 'string', description: 'JA metninde AYNEN ve yalnız bir kere geçen parça (⟨Ar⟩ içermez)' }, yeni: { type: 'string' } } } } } } } } }
const r = await parallel(args.dosyalar.map(d => () => agent(`Sen Risale-i Nur'a ve Osmanlıcaya vâkıf, anadil seviyesinde Japonca bilen bir editörsün.
Risale-i Nur'da aynı paragraf birden çok kitapta geçer; bir kere çevrilip ötekilere yapıştırıldı. Bazı yerlerde iki kitabın Türkçe metni birkaç kelime farklıdır. Dosyadaki her iş (#no): "ESKİ" = çevirisi yapılan metin, "YENİ" = yapıştırıldığı kitaptaki metin, "JA" = yapıştırılan çeviri.
Önce ${K}/CEVIRI_KILAVUZU.md dosyasını oku. Sonra ${K}/calisma/denetim/${d}.txt dosyasının TAMAMINI oku ve her işte karar ver: YENİ metne göre Japonca değişmeli mi?
- Mana farkı varsa (başka kelime, sayı, isim, eklenen/çıkan ibare, olumsuzluk, zaman/özne değişimi, başlıkta sıra farkı, "vücud/vücub" gibi) değiştir.
- İmla, ek, eşanlamlı ek kalıbı, tekil/çoğul gibi Japoncada karşılığı aynı kalan farklar; YENİ'deki dizgi hatası (ör. "vesus eden", "kaao tta") değişiklik gerektirmez. JA zaten YENİ'ye de uyuyorsa değiştirme.
- YENİ metinde sona yapışmış bir başlık gibi (ör. "utanıyorlar … Üçüncü Muhal") JA'da eksik kalan bir unsur varsa ekle.
- "eski" JA'da harfi harfine ve yalnız bir kere geçmeli (gerekirse uzat); "yeni" konunca cümle düzgün olmalı; yalnız farkın gerektirdiği kadar değiştir. Paragraf başına başlık vb. eklenecekse ilk/son cümleyi eski olarak ver.
Yalnız değişmesi gerekenleri bildir. Hiç dosya değiştirme, git kullanma.`, { label: d, phase: 'Fark denetimi', schema: S, model: args.model, effort: 'xhigh' })))
return args.dosyalar.map((d, i) => ({ d, ...(r[i] || { hata: true }) }))
