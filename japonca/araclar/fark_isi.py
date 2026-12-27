#!/usr/bin/env python3
"""Yapıştırılan birimlerde kaynak ile hedefin Türkçesi arasındaki farkları iş dosyalarına yazar.
Kullanım: fark_isi.py <kalan.json> <dosya sayısı>   → calisma/denetim/fark_NN.txt, calisma/denetim/fark.json"""
import sys, difflib
from ortak import *
TEM = lambda t: re.sub(r'\s+', ' ', AR_RUN.sub('⟨Ar⟩', re.sub(r'\[Meali:.*?\](?=\s|$|[,.;:!?)}"”»\'’]|⟦)', '', PISARET.sub(' ', t), flags=re.S))).strip()
def main():
    K = json.load(open(sys.argv[1])); nd = int(sys.argv[2]); D = Depo(); grup = {}
    for kod in KODLAR:
        U = birimler(kod); x = 0
        while x < len(U):
            y = x + 1
            if U[x]['ref']:
                while y < len(U) and U[y]['ref'] == []: y += 1
                grup[U[x]['id']] = ' '.join(u['metin'] for u in U[x:y])
            x = y
    IS = []
    for ref, ops, hed in K:
        if hed[0] not in grup: continue          # elle düzeltilmiş
        a = TEM(' '.join(D.kaynak[r]['metin'] for r in ref)).split(); b = TEM(grup[hed[0]]).split(); f = lambda L: [''.join(norm(w)) for w in L]
        sm = [o for o in difflib.SequenceMatcher(None, f(a), f(b), autojunk=False).get_opcodes() if o[0] != 'equal']
        B = []; 
        for o in sm:
            if B and o[1] - B[-1][1] < 14: B[-1][1] = o[2]; B[-1][3] = o[4]
            else: B.append([o[1], o[2], o[3], o[4]])
        fr = ['   ESKİ: …%s…\n   YENİ: …%s…' % (' '.join(a[max(0, i - 9):j + 9]), ' '.join(b[max(0, k - 9):l + 9])) for i, j, k, l in B]
        ja = '\n\n'.join(PISARET.sub('', D.coz(r) or '') for r in ref)
        IS.append({'ref': ref, 'hedef': hed, 'ja': ja, 'fark': fr})
    json.dump(IS, open(os.path.join(CAL, 'denetim', 'fark.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    T = sum(len(x['ja']) + 300 for x in IS); d = 1; boy = 0; f = open(os.path.join(CAL, 'denetim', 'fark_01.txt'), 'w', encoding='utf-8')
    for n, x in enumerate(IS, 1):
        if boy > T / nd: d += 1; boy = 0; f.close(); f = open(os.path.join(CAL, 'denetim', 'fark_%02d.txt' % d), 'w', encoding='utf-8')
        f.write('#%d (çeviri %s; yapıştırıldığı yer %s)\n%s\n   JA: %s\n\n' % (n, ' '.join(x['ref']), ' '.join(x['hedef'][:3]), '\n'.join(x['fark']), AR_RUN.sub('⟨Ar⟩', x['ja']))); boy += len(x['ja']) + 300
    print(len(IS), 'iş', d, 'dosya')
if __name__ == '__main__': main()
