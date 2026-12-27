#!/usr/bin/env python3
"""Bağımsız denetim için rastgele sayfa örneklemi: calisma/denetim/<tur>_NN.txt  Kullanım: orneklem.py <tur> <tohum> <dosya sayısı> <sayfa sayısı>"""
import sys, random, math
from ortak import *
def main():
    tur, toh, nd, ns = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    R = random.Random(toh); D = Depo()
    ag = {k['kod']: math.sqrt(k['sayfa_sayisi']) for k in KITAPLAR}; T = sum(ag.values()); S = []
    for k in KITAPLAR:
        U = birimler(k['kod']); say = sorted({u['sayfa'] for u in U if u['tur'] == 'metin'})
        for p in R.sample(say, min(len(say), max(2, round(ns * ag[k['kod']] / T)))): S.append((k, p, [u for u in U if u['sayfa'] == p and u['tur'] != 'ayrac']))
    R.shuffle(S); os.makedirs(os.path.join(CAL, 'denetim'), exist_ok=True); nb = 0
    for i in range(nd):
        with open(os.path.join(CAL, 'denetim', '%s_%02d.txt' % (tur, i + 1)), 'w', encoding='utf-8') as f:
            for k, p, U in S[i::nd]:
                f.write('\n######## %s — sayfa %d\n' % (k['ad'], p)); x = 0
                while x < len(U):
                    u = U[x]; y = x + 1; ids = [u['id']]
                    if u['ref'] == ['*'] or u['ref'] == []: x = y; continue
                    if u['ref']:
                        ids = u['ref']
                        while y < len(U) and U[y]['ref'] == []: y += 1
                    nb += 1
                    f.write('\n[%s]\nTR: %s\nJA: %s\n' % (' '.join(ids), '\n'.join(v['metin'] for v in U[x:y]), '\n'.join(D.coz(r) or '〔未訳〕' for r in ids))); x = y
    print('sayfa', len(S), 'birim', nb)
if __name__ == '__main__': main()
