#!/usr/bin/env python3
"""Derlenmiş kitapları kaynakla sayfa sayfa karşılaştırır: boş sayfa, uzunluk oranı, Arapça/paragraf eksiği, Türkçe artık.
Kullanım: denetle.py [kod ...]"""
import sys, os, re, json, statistics, collections
from ortak import *
TR = re.compile(r'[a-zA-ZçğıöşüÇĞİÖŞÜâîûÂÎÛ]{3,}(?:[\s,]+[a-zA-ZçğıöşüÇĞİÖŞÜâîûÂÎÛ\'’]{2,}){2,}')
AR = re.compile(r'[\u0621-\u064A]')
def oku(yol): return [json.loads(l) for l in open(yol, encoding='utf-8')]
def main():
    ayr = '-v' in sys.argv
    for k in KITAPLAR:
        kod = k['kod']
        sec = [a for a in sys.argv[1:] if not a.startswith('-')]
        if sec and kod not in sec: continue
        hd = os.path.join(KOK, 'japonca', k['klasor'], kod + '.jsonl')
        if not os.path.exists(hd): print(kod, 'YOK'); continue
        A, B = oku(os.path.join(KOK, k['klasor'], kod + '.jsonl')), oku(hd)
        assert [a['sayfa'] for a in A] == [b['sayfa'] for b in B]
        s = collections.defaultdict(list); or_ = []
        for a, b in zip(A, B):
            ta = re.sub(r'\[Meali:.*?\]', '', a['metin'], flags=re.S); tb = b['metin']
            na, nb = len(re.sub(r'\W', '', re.sub(r'[\u0600-\u06FF]', '', ta))), len(re.sub(r'\W', '', re.sub(r'[\u0600-\u06FF]', '', re.sub(r'［意味：.*?］', '', tb, flags=re.S))))
            if a['metin'].strip() and not tb.strip(): s['boş'].append(a['sayfa'])
            if not a['metin'].strip() and tb.strip(): s['fazla'].append(a['sayfa'])
            if '未訳' in tb: s['未訳'].append(a['sayfa'])
            if '⟦' in tb or '%KOPYA' in tb or '@@' in tb: s['işaret'].append(a['sayfa'])
            if TR.search(tb): s['latin'].append((a['sayfa'], TR.search(tb).group(0)[:50]))
            if na > 300: or_.append((nb / na, a['sayfa']))
            ca, cb = len(AR.findall(ta)), len(AR.findall(tb))
            s['ar'].append((ca, cb))
        r = [x for x, _ in or_]; m = statistics.median(r) if r else 0
        kot = [(p, round(x, 2)) for x, p in or_ if x < m * .6 or x > m * 1.6]
        print('%-12s sayfa %d  medyan oran %.2f  uç sayfa %d  arapça harf %d/%d  %s' % (kod, len(A), m, len(kot), sum(x[1] for x in s['ar']), sum(x[0] for x in s['ar']),
              {k2: (len(v), v[:6]) for k2, v in s.items() if k2 != 'ar' and v}))
        if ayr: print('   uç:', kot[:40])
if __name__ == '__main__': main()
