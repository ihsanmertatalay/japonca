#!/usr/bin/env python3
"""Denetim bulgularını düzeltme dosyalarına işler.
  uygula.py bulgu <sonuç.json> [atla.json]   : [{id, eski, yeni}] → calisma/duzeltme/<kod>_995.txt
  uygula.py fark <sonuç.json>                : [{no, degistir}] + calisma/denetim/fark.json → ref_duzelt.json + <kod>_996.txt
  uygula.py kontrol                          : bütün birimlerin çözülebildiğini doğrular"""
import sys, collections
from ortak import *
def oku(no): return {k: oku_ceviri(os.path.join(P_DUZ, '%s_%s.txt' % (k, no))) for k in KODLAR}
def yaz(no, X):
    for k, d in X.items():
        if d: open(os.path.join(P_DUZ, '%s_%s.txt' % (k, no)), 'w', encoding='utf-8').write('\n\n'.join('@@ %d\n%s' % (n, d[n]) for n in sorted(d)) + '\n')
def bulgu(L):
    D = Depo(); X = oku('995'); ok = 0; kalan = []
    def yap(uid, e, y, der=0):
        h = D.ham.get(uid)
        if h is None or der > 4: return False
        if h.startswith('%KOPYA'):
            sat = h.split('\n')
            for i, s in enumerate(sat[1:], 1):          # fark yönergesinde geçiyorsa orada düzelt
                m = re.match(r'^%DEGISTIR (.*?) ⇒ ?(.*)$', s)
                if m and m.group(2).count(e) == 1:
                    sat[i] = '%%DEGISTIR %s ⇒ %s' % (m.group(1), m.group(2).replace(e, y)); yeni = '\n'.join(sat); break
            else: return any(yap(r, e, y, der + 1) for r in sat[0].split()[1:])
        else:
            if h.count(e) != 1: return False
            yeni = h.replace(e, y)
        k, n = uid.split(':'); D.ham[uid] = yeni; X[k][int(n)] = yeni; return True
    for b in L:
        if b['eski'] != b['yeni'] and yap(b['id'], b['eski'], b['yeni']): ok += 1
        else: kalan.append(b)
    yaz('995', X); print('uygulanan', ok, 'kalan', len(kalan))
    for b in kalan: print(json.dumps(b, ensure_ascii=False))
def fark(L):
    D = Depo(); IS = json.load(open(os.path.join(CAL, 'denetim', 'fark.json'), encoding='utf-8')); X = oku('996')
    RD = json.load(open(os.path.join(CAL, 'ref_duzelt.json'), encoding='utf-8')); ok = 0; kalan = []
    for b in L:
        x = IS[b['no'] - 1]; js = [PISARET.sub('', D.coz(r)) for r in x['ref']]; t = '\n'.join(js); g = []; hata = None
        for d in b['degistir']:
            e, y = d['eski'].strip('\n'), d['yeni'].strip('\n')
            if t.count(e) != 1 or '\n' in e or ' ⇒ ' in e + y: hata = (t.count(e), e); break
            t = t.replace(e, y); g.append('%%DEGISTIR %s ⇒ %s' % (e, y.replace('\n', '')))
        if hata or not g: kalan.append((b, hata)); continue
        if any('\n' in d['yeni'].strip('\n') for d in b['degistir']):      # yönerge tek satırlıktır; satır eklenecekse tam metin yazılır
            assert not AR_RUN.search(t), b['no']
            for uid in x['hedef']: k, n = uid.split(':'); X[k][int(n)] = t; RD[uid] = None
            ok += 1; continue
        for uid in x['hedef']:
            k, n = uid.split(':'); X[k][int(n)] = '\n'.join(['%KOPYA ' + ' '.join(x['ref'])] + g); RD[uid] = None
        ok += 1
    yaz('996', X); json.dump(RD, open(os.path.join(CAL, 'ref_duzelt.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('uygulanan', ok, 'kalan', len(kalan))
    for b in kalan: print(json.dumps(b, ensure_ascii=False))
def kontrol():
    D = Depo(); n = h = 0
    for k in KODLAR:
        for u in birimler(k):
            if u['tur'] == 'ayrac' or u['ref'] in ([], ['*']): continue
            for r in (u['ref'] or [u['id']]):
                n += 1
                try: assert D.coz(r)
                except Exception as e: h += 1; print('HATA', u['id'], r, repr(e)[:200])
    print('birim', n, 'hata', h)
if __name__ == '__main__':
    if sys.argv[1] == 'kontrol': kontrol()
    else: {'bulgu': bulgu, 'fark': fark}[sys.argv[1]](json.load(open(sys.argv[2], encoding='utf-8')))
