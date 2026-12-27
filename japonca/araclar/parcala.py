#!/usr/bin/env python3
"""Yeni (tekrar olmayan) birimleri çeviri parçalarına böler. Kullanım: parcala.py <kod> [...]"""
import sys, os, re, json, glob
from ortak import *
HEDEF = 26000
def terimler():
    R = []
    for l in open(os.path.join(KOK, 'japonca', 'terimler.tsv'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        a = l.rstrip('\n').split('\t')
        R.append(([' '.join(norm(k)) for k in a[0].split('|')], a[1], a[2] if len(a) > 2 else ''))
    return R
EK = r"(?:y?[iu]n?|n[iu]n?|y?[ae]|[dt][ae]n?|y?l[ae]|l[ae]r\w*|[iu]m\w*|s[iu]\w*|d[iu]r|ki)?"
def sec_terim(R, metin):
    n = ' ' + ' '.join(norm(re.sub(r'\bA\d+\b', '', metin))) + ' '
    out = []
    for ks, ja, nt in R:
        for k in ks:
            if (re.search(' ' + re.escape(k) + EK + ' ', n) if len(k.split()[-1]) <= 5 else ' ' + k in n):
                out.append('%s → %s%s' % (ks[0], ja, ('  ※' + nt) if nt else '')); break
    return out
def altili(metin):
    w = norm(metin)
    return {tuple(w[a:a + 6]) for a in range(len(w) - 5)} or {tuple(w)}
def oran(u, hs, D):
    a = altili(u['metin']); b = set()
    for h in hs: b |= altili(D.kaynak[h]['metin'])
    return len(a & b) / len(a)
def yaz(kod, no, U, i, j, R, D, yol, yalniz=None):
    B = U[i:j]
    ic = []; bekle = []; icinde = {u['id'] for u in B if u['ref'] is None}
    for u in B:
        num = int(u['id'].split(':')[1])
        if u['tur'] == 'ayrac': continue
        if u['ref'] is not None:
            if u['ref'] == [] : continue
            t = re.sub(r'\[Meali:.*?\]', '', u['metin'])
            ja = None
            if D and u['ref']:
                ps = [D.coz(r) for r in u['ref']]
                ja = '／'.join(p for p in ps if p) if all(ps) else None
            ic.append('== %d (tekrar; ÇEVRİLMEYECEK) %s%s' % (num, t[:160] + ('…' if len(t) > 160 else ''), ('\n   → ' + ja[:120] + ('…' if len(ja) > 120 else '')) if ja else ''))
            continue
        if yalniz is not None and num not in yalniz:
            t = D.coz(u['id']) or ''
            if abs(min(abs(num - y) for y in yalniz)) <= 1 and t: ic.append('== %d (çevrildi; bağlam) → %s' % (num, t if len(t) < 500 else t[:250] + ' … ' + t[-250:]))
            continue
        hs = u.get('ipucu', [])
        hazir = [h for h in hs if D.coz(h)]
        ayni = [h for h in hs if h in icinde and h != u['id']]
        if hs and not hazir and not ayni and yalniz is None and oran(u, hs, D) >= .5:
            ic.append('== %d (sonra çevrilecek, ATLA) %s…' % (num, re.sub(r'\[Meali:.*?\]', '', u['metin'])[:200])); continue
        bekle.append(num)
        m, L = ayikla(u['metin'])
        s = '@@ %d%s\n%s' % (num, ' [başlık]' if u['tur'] == 'baslik' else '', m)
        ben = [(h, D.kaynak[h]['metin'], D.coz(h)) for h in hazir]
        if ayni: s += '\n~~ (bu parçadaki @@ %s ile kısmen aynı; ortak kısımların çevirisi aynı olsun)' % ', '.join(str(int(h.split(':')[1])) for h in ayni)
        for h, k, jt in ben[:4]:
            s += '\n~~ BENZER %s\n~~ KAYNAK: %s\n~~ ÇEVİRİSİ: %s' % (h, re.sub(r'\[Meali:.*?\]', '', k), jt.replace('\n', '⏎'))
        ic.append(s)
    json.dump(bekle, open(yol[:-4] + '.json', 'w'))
    if not bekle:
        if os.path.exists(yol): os.remove(yol)
        return 0
    govde = '\n\n'.join(ic)
    bk = set(bekle)
    T = sec_terim(R, '\n'.join(re.sub(r'\[Meali:.*?\]', lambda m: m.group(0)[7:], u['metin']) for u in B if int(u['id'].split(':')[1]) in bk))
    onc = [u['metin'] for u in U[max(0, i - 3):i] if u['tur'] != 'ayrac']
    son = [u['metin'] for u in U[j:j + 2] if u['tur'] != 'ayrac']
    kis = lambda x: x if len(x) < 700 else '…' + x[-700:]
    with open(yol, 'w', encoding='utf-8') as f:
        f.write('# PARÇA %s_%03d — %s (sayfa %d–%d)\n\n' % (kod, no, ADLAR[kod], B[0]['sayfa'], B[-1]['sayfa']))
        f.write('## Terimler (bu parçada geçenler; bağlayıcı)\n' + '\n'.join(T) + '\n\n')
        f.write('## Önceki bağlam (çevrilmeyecek)\n' + '\n'.join(kis(x) for x in onc) + '\n\n')
        f.write('## BİRİMLER\n\n' + govde + '\n\n')
        f.write('## Sonraki bağlam (çevrilmeyecek)\n' + '\n'.join(x[:300] for x in son) + '\n')
    return len(bekle)
def ek_parcalar(kod, U, R, D):
    """çevrilmemiş kalan (ertelenen) birimlerden ek parçalar: <kod>_9NN"""
    K = [x for x, u in enumerate(U) if u['ref'] is None and D.ham.get(u['id']) is None]
    var = [int(os.path.basename(f)[-7:-4]) for f in glob.glob(os.path.join(P_CEV, kod + '_9??.txt'))]
    n = max(var + [900]); out = []; grup = []; boy = 0
    for x in K + [None]:
        if x is None or boy > HEDEF:
            if grup:
                n += 1
                out.append((n, grup)); grup = []; boy = 0
            if x is None: break
        grup.append(x); boy += len(U[x]['metin'])
    for n, g in out:
        yaz(kod, n, U, max(0, g[0] - 1), g[-1] + 2, R, D, os.path.join(P_PARCA, '%s_%03d.txt' % (kod, n)), yalniz={int(U[x]['id'].split(':')[1]) for x in g})
    return ['%s_%03d' % (kod, n) for n, g in out]
def main():
    R = terimler()
    os.makedirs(P_PARCA, exist_ok=True)
    D = Depo()
    ek = '--ek' in sys.argv
    for kod in [a for a in sys.argv[1:] if not a.startswith('--')]:
        U = birimler(kod)
        if ek:
            print(json.dumps(ek_parcalar(kod, U, R, D))); continue
        plan = os.path.join(P_PARCA, kod + '.json')
        if os.path.exists(plan): PL = json.load(open(plan))   # sınırlar sabit; yalnız içerik tazelenir
        else:
            PL = []; i = 0; boy = 0
            topla = sum(len(u['metin']) for u in U if u['ref'] is None)
            adet = max(1, round(topla / HEDEF)); hed = topla / adet
            for x, u in enumerate(U):
                e = len(u['metin']) if u['ref'] is None else 0
                if boy and ((u['tur'] == 'baslik' and u['ref'] is None and boy > hed * .8) or boy + e > hed * 1.15):
                    PL.append([i, x]); i = x; boy = 0
                boy += e
            if boy < hed * .25 and PL: PL[-1][1] = len(U)
            else: PL.append([i, len(U)])
            json.dump(PL, open(plan, 'w'))
        L = []
        for n, (i, j) in enumerate(PL, 1):
            p = '%s_%03d' % (kod, n)
            if os.path.exists(os.path.join(P_CEV, p + '.txt')): continue   # çevrilmiş parçaya dokunma
            if yaz(kod, n, U, i, j, R, D, os.path.join(P_PARCA, p + '.txt')): L.append(p)
        print(json.dumps(L))
if __name__ == '__main__': main()
