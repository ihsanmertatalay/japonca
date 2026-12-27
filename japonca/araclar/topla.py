#!/usr/bin/env python3
"""Derlenmiş 50 kitaptan japonca/kitaplar.json, japonca/tum_sayfalar.jsonl ve README.md üretir."""
import os, json, re
from ortak import *
J = os.path.join(KOK, 'japonca')
KJA = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(os.path.join(J, 'kitap_adlari.tsv'), encoding='utf-8') if '\t' in l}
def main():
    L = []; top = []; harf = 0
    for k in KITAPLAR:
        d = os.path.join(J, k['klasor']); P = [json.loads(l) for l in open(os.path.join(d, k['kod'] + '.jsonl'), encoding='utf-8')]
        F = json.load(open(os.path.join(d, 'fihrist.json'), encoding='utf-8'))
        assert not any('未訳' in p['metin'] for p in P), k['kod']
        assert len(P) == k['sayfa_sayisi'], k['kod']
        harf += sum(len(re.sub(r'[\s\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]', '', p['metin'])) for p in P)
        L.append({'sira': k['sira'], 'kod': k['kod'], 'ad': KJA[k['kod']], 'asil_ad': k['ad'], 'grup': k['grup'], 'klasor': k['klasor'], 'ilk_sayfa': k['ilk_sayfa'], 'son_sayfa': k['son_sayfa'],
                  'sayfa_sayisi': len(P), 'fihrist_girdisi': len(F), 'bos_sayfalar': [p['sayfa'] for p in P if not p['metin'].strip()]})
        top += P
    json.dump(L, open(os.path.join(J, 'kitaplar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(J, 'tum_sayfalar.jsonl'), 'w', encoding='utf-8').write(''.join(json.dumps(p, ensure_ascii=False) + '\n' for p in top))
    tablo = lambda g: '| 番号 | 書名 | 原題 | ページ |\n|---|---|---|---|\n' + '\n'.join('| %02d | [%s](%s/%s_tam.md) | %s | %d–%d |' % (x['sira'], x['ad'], x['klasor'], x['kod'], x['asil_ad'], x['ilk_sayfa'], x['son_sayfa']) for x in L if x['grup'] == g)
    s = open(os.path.join(J, 'araclar', 'README_sablon.md'), encoding='utf-8').read()
    s = s.replace('{BUYUK}', tablo('buyuk')).replace('{KUCUK}', tablo('kucuk')).replace('{SAYFA}', format(len(top), ',')).replace('{HARF}', '%d万' % round(harf / 1e4)).replace('{HARF_TR}', '%.1f milyon' % (harf / 1e6))
    open(os.path.join(J, 'README.md'), 'w', encoding='utf-8').write(s)
    print('kitap', len(L), 'sayfa', len(top), 'harf', harf)
if __name__ == '__main__': main()
