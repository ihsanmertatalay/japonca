#!/usr/bin/env python3
"""Kaynak sayfalardan çeviri birimleri (mantıkî paragraflar) üretir ve kitaplar arası
tekrarları önceki kitaplardaki birimlere bağlar.

Çıktı: calisma/birimler/<kod>.jsonl  — her satır bir birim:
  id, tur (baslik|metin|arapca|ayrac), sayfa (ilk sayfa), metin (⟦P#⟧ sayfa işaretli),
  ref (aynı metnin çevrildiği birim(ler)in id listesi) veya null, ipucu (benzer birim id'leri)
"""
import json, re, unicodedata, collections, difflib, os, sys
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CIKTI = os.environ.get('BIRIM_CIKTI') or os.path.join(KOK, 'japonca', 'calisma', 'birimler')
AR = r'\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufefc'
ARX = re.compile('[%s]' % AR)
SEP = re.compile(r'^\*( ?\*)+$')
TERM = '.!?:;…"”»)}]*'

def norm(s):
    s = re.sub(r'\[Meali:.*?\]', '', s)
    s = re.sub(r'⟦P\d+⟧', ' ', s)
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('ı', 'i').replace('ـ', '').replace('ٱ', 'ا')
    s = re.sub(r"[’'`´‘ʼ]", '', s)
    return re.findall(r'[^\W_]+', s)

def temizle(l):
    l = l.replace('|@', '').replace('﹛', '﴿').replace('|﹜', '﴾').replace('﹜', '﴾')
    l = re.sub(r'^~', '', l)
    l = re.sub(r'(?<=[a-zçğışöüâîû.,?!"”])>(?=\S)', ' ', l)
    l = re.sub(r'\s+', ' ', l).strip()
    return l

def arapca_mi(l):
    t = re.sub(r'\[Meali:.*\]$', '', l).strip()
    if not ARX.search(t): return False
    return not re.search('[A-Za-zçğışöüâîûÇĞİŞÖÜÂÎÛ]', t)

def kucuk(l):
    return bool(l) and (l[0].islower() or l[0] in ',;.)' )

def devam_bitimi(l):
    """satır cümle ortasında mı bitiyor"""
    t = re.sub(r'\[Meali:.*\]$', '', l).strip()
    return bool(t) and t[-1] not in TERM

def yukle():
    K = json.load(open(os.path.join(KOK, 'kitaplar.json')))
    out = collections.OrderedDict()
    for k in K:
        d = os.path.join(KOK, k['klasor'])
        P = [json.loads(x) for x in open(os.path.join(d, k['kod'] + '.jsonl'))]
        F = json.load(open(os.path.join(d, 'fihrist.json')))
        out[k['kod']] = (k, P, F)
    return out

def satirlar(P):
    for p in P:
        for l in p['metin'].split('\n'):
            l = temizle(l)
            if l: yield p['sayfa'], l

def birlestir(kod, P, F, kanit=None):
    """satırları mantıkî paragraflara birleştirir"""
    bas = collections.defaultdict(set)
    for f in F: bas[f['sayfa']].add(' '.join(norm(f['baslik'])))
    S = []
    for sayfa, l in satirlar(P):
        n = ' '.join(norm(l))
        if SEP.match(l): tur = 'ayrac'
        elif n and any(n == b for b in bas[sayfa]): tur = 'baslik'
        elif arapca_mi(l): tur = 'arapca'
        else: tur = 'metin'
        S.append([tur, sayfa, l])
    U = []
    i = 0
    n = len(S)
    while i < n:
        tur, sayfa, l = S[i]
        u = {'tur': tur, 'sayfa': sayfa, 'metin': l}
        son = sayfa
        sonl = l
        i += 1
        if tur in ('ayrac', 'baslik'):
            U.append(u); continue
        while i < n:
            t2, s2, l2 = S[i]
            if t2 in ('ayrac', 'baslik'): break
            ok = False
            yeni = s2 != son
            if t2 == 'metin' and sonl and arapca_mi(sonl) and kucuk(l2): ok = True
            elif t2 == 'metin' and not arapca_mi(sonl) and kucuk(l2) and not re.match(r'^[a-z]\)', l2): ok = True
            elif t2 == 'metin' and yeni and not arapca_mi(sonl) and devam_bitimi(sonl) and len(sonl) > 70: ok = True
            elif t2 == 'arapca' and tur != 'arapca' and not arapca_mi(sonl) and devam_bitimi(sonl):
                # arapça ibareden sonra küçük harfle devam ediyorsa cümle içidir
                j = i + 1
                while j < n and S[j][0] == 'arapca' : j += 1
                if j < n and S[j][0] == 'metin' and kucuk(S[j][2]): ok = True
            elif t2 == 'arapca' and yeni and arapca_mi(sonl) and '[Meali' not in sonl and devam_bitimi(sonl) and sonl[-1] != '٭': ok = True
            elif l2 in ('}', ')', ']'): ok = True
            if not ok and yeni and kanit is not None and t2 == 'metin' and not arapca_mi(sonl):
                a, b = norm(sonl)[-5:], norm(l2)[:5]
                if len(a) == 5 and len(b) == 5 and tuple(a + b) in kanit: ok = True
            if not ok: break
            u['metin'] += (' ⟦P%d⟧ ' % s2 if yeni else ' ') + l2
            if tur == 'arapca' and t2 == 'metin': u['tur'] = tur = 'metin'
            son = s2; sonl = l2
            i += 1
        U.append(u)
    return U

def main():
    B = yukle()
    # sayfa sonu kanıtı: başka kitapta aynı satır içinde geçen 10'lu kelime dizileri
    sinir = set()
    for kod, (k, P, F) in B.items():
        L = list(satirlar(P))
        for (s1, l1), (s2, l2) in zip(L, L[1:]):
            if s1 != s2:
                a, b = norm(l1)[-5:], norm(l2)[:5]
                if len(a) == 5 and len(b) == 5: sinir.add(tuple(a + b))
    kanit = set()
    for kod, (k, P, F) in B.items():
        for s, l in satirlar(P):
            w = norm(l)
            for i in range(len(w) - 9):
                t = tuple(w[i:i + 10])
                if t in sinir: kanit.add(t)
    print('sayfa sınırı', len(sinir), 'kanıtlı', len(kanit))
    os.makedirs(CIKTI, exist_ok=True)
    ind = collections.defaultdict(list)   # ilk 3 kelime -> birim id
    kisa = {}
    can = {}
    parmak = {}                            # 6'lı dizi -> birim id (ipucu)
    top = collections.Counter()
    ortog = collections.Counter(); farklar = []
    for kod, (k, P, F) in B.items():
        U = birlestir(kod, P, F, kanit)
        W = []; bs = []
        for x, u in enumerate(U):
            u['id'] = '%s:%05d' % (kod, x + 1)
            u['_w'] = norm(u['metin'])
            bs.append(len(W)); W += u['_w']
        bs.append(len(W))
        bas_ix = {}
        for x, b in enumerate(bs):
            if x < len(U): bas_ix.setdefault(b, x)
        x = 0
        say = collections.Counter()
        while x < len(U):
            u = U[x]; w = u['_w']; ch = len(' '.join(w))
            u['ref'] = None
            if u['tur'] == 'ayrac' or not w:
                u['ref'] = ['*'] ; x += 1; continue
            key = (u['tur'] == 'baslik', ' '.join(w))
            if len(w) < 4 or u['tur'] == 'baslik':
                if ' '.join(w) in kisa: u['ref'] = [kisa[' '.join(w)]]; say['ref'] += ch
                else: kisa[' '.join(w)] = u['id']; can[u['id']] = w; say['yeni'] += ch
                x += 1; continue
            # akış eşleme
            i = bs[x]; refs = []; hedef = None; j = i
            while True:
                aday = ind.get(tuple(W[j:j + 3]), [])
                en = None
                for cid in aday:
                    cw = can[cid]; m = len(cw)
                    seg = W[j:j + m]
                    if seg == cw: r = (m, 0, cid)
                    else:
                        if en and en[0] >= m: continue
                        seg = W[j:j + m + max(2, m // 25)]
                        sm = difflib.SequenceMatcher(None, cw, seg, autojunk=False)
                        ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
                        # sondaki fazlalığı at
                        uzun = len(seg)
                        if ops and ops[-1][0] == 'insert' and ops[-1][2] == m: uzun = ops[-1][3]; ops.pop()
                        kotu = 0
                        for tag, a1, a2, b1, b2 in ops:
                            s1, s2 = ''.join(cw[a1:a2]), ''.join(seg[b1:b2])
                            if tag == 'replace' and difflib.SequenceMatcher(None, s1, s2).ratio() >= .6: continue
                            if len(s1) + len(s2) <= 2: continue
                            kotu += max(a2 - a1, b2 - b1)
                        if kotu > 0.0: 
                            if kotu <= m * .03 and m > 40: farklar.append((cid, u['id'], [(' '.join(cw[o[1]:o[2]]), ' '.join(seg[o[3]:o[4]])) for o in ops][:4]))
                            continue
                        if len(ops) > max(1, m * .15): continue
                        r = (uzun, 1, cid)
                    if en is None or r[0] > en[0]: en = r
                if en is None: break
                refs.append(en[2]); j += en[0]
                if j in bas_ix and j > i:
                    hedef = bas_ix[j]; break
                if j >= len(W): hedef = len(U); break
            if hedef is not None and hedef > x and not any(U[y]['tur'] == 'ayrac' for y in range(x, hedef)):
                u['ref'] = refs
                # birden çok kaynak birim tek birime denk geldiyse işaretle
                for y in range(x, hedef):
                    say['ref'] += len(' '.join(U[y]['_w']))
                    if y > x: U[y]['ref'] = []; U[y]['ref_bas'] = u['id']
                x = hedef; continue
            # yeni birim
            ip = collections.Counter()
            for a in range(0, len(w) - 5):
                c = parmak.get(tuple(w[a:a + 6]))
                if c: ip[c] += 1
            top_ip = [c for c, v in ip.most_common(6) if v >= 12 or v * 2 >= len(w) - 5]
            if top_ip: u['ipucu'] = top_ip; say['ipuclu'] += ch
            say['yeni'] += ch
            can[u['id']] = w
            ind[tuple(w[:3])].append(u['id'])
            for a in range(0, len(w) - 5): parmak.setdefault(tuple(w[a:a + 6]), u['id'])
            x += 1
        with open(os.path.join(CIKTI, kod + '.jsonl'), 'w') as f:
            for u in U:
                u.pop('_w')
                f.write(json.dumps({a: u[a] for a in ('id', 'tur', 'sayfa', 'metin', 'ref', 'ref_bas', 'ipucu') if a in u}, ensure_ascii=False) + '\n')
        top.update(say)
        print('%-13s birim %6d  yeni %8d  tekrar %8d  (yeni içinde benzerli %d)' % (kod, len(U), say['yeni'], say['ref'], say['ipuclu']))
    print(dict(top))
    json.dump(farklar, open('/dev/null', 'w'), ensure_ascii=False)
if __name__ == '__main__': main()
