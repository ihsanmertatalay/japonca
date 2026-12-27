#!/usr/bin/env python3
"""Çeviri birimlerinden kitapları derler (kaynakla aynı klasör düzeninde).
Kullanım: derle.py [kod ...]   (boşsa çevirisi tamamlanmış bütün kitaplar)"""
import sys, os, re, json, collections
from ortak import *
CUMLE = re.compile(r'[。！？](?:[」』）〕］]*)')
KJA = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(os.path.join(KOK, 'japonca', 'kitap_adlari.tsv'), encoding='utf-8') if '\t' in l}
FJA_YOL = os.path.join(CAL, 'fihrist_ja.json')
FJA = json.load(open(FJA_YOL)) if os.path.exists(FJA_YOL) else {}

def sinirlar(t, SON='。！？'):
    """metinde sayfa kırığının konabileceği konumlar (paragraf başı / cümle sonu, ayraç dışı)"""
    S = {0}
    der = 0
    for i, c in enumerate(t):
        if c in '［〔': der += 1
        elif c in '］〕': der = max(0, der - 1)
        if c == '\n': S.add(i + 1)
        elif c in SON and der == 0:
            j = i + 1
            while j < len(t) and t[j] in '」』）〕］': j += 1
            S.add(j)
    return sorted(S)

ISK = lambda x: re.sub(r'[^\u0621-\u064A]', '', x).translate(str.maketrans('آأإىئؤة', 'اااييوه', 'ء'))
def ar_uyarla(ja, kaynak):
    """yapıştırılan çevirideki Arapça ibareleri, harfleri aynıysa hedef kitabın kendi imlasıyla (hareke) değiştirir"""
    K = {}
    for a in AR_RUN.findall(re.sub(r'\[Meali:.*?\]', '', PISARET.sub(' ', kaynak), flags=re.S)): K.setdefault(ISK(a), a)
    return AR_RUN.sub(lambda m: K.get(ISK(m.group(0)), m.group(0)) if ISK(m.group(0)) else m.group(0), ja)

def grup_yapistir(G, jas):
    """G: hedef birimler (kaynak metinli); jas: yapıştırılacak çeviriler → [(sayfa|None, metin)]"""
    ja = ar_uyarla('\n\n'.join(PISARET.sub('', x) for x in jas), '\n'.join(u['metin'] for u in G))
    kirik = []; w = 0; say = G[0]['sayfa']
    for u in G:
        if u['sayfa'] != say and u['sayfa'] > say: kirik.append((w, u['sayfa'])); say = u['sayfa']
        parts = PISARET.split(u['metin'])
        w += len(norm(parts[0]))
        for k in range(1, len(parts), 2):
            say = int(parts[k]); kirik.append((w, say)); w += len(norm(parts[k + 1]))
    if not kirik: return ja
    S = sinirlar(ja); out = ja; ek = []
    for ww, p in kirik:
        h = ww / max(1, w) * len(ja)
        ps = min(S, key=lambda s: abs(s - h))
        if ps <= (ek[-1][0] if ek else 0) or ps >= len(ja):      # sayfa boş kalacaksa virgülden böl
            S2 = [s for s in sinirlar(ja, '。！？、') if (ek[-1][0] if ek else 0) < s < len(ja)]
            if S2: ps = min(S2, key=lambda s: abs(s - h))
        ek.append((ps, p))
    for pos, p in reversed(ek): out = out[:pos].rstrip('\n') + '⟦P%d⟧' % p + ('\n\n' if out[:pos].endswith('\n') else '') + out[pos:]
    return out

def baslik_sade(j):
    j = re.sub(r'\s*\n\s*', ' ', j).strip().rstrip('：:。')
    if (j[0] + j[-1]) in ('（）', '〔〕') and not re.search('[（）〔〕]', re.sub('（[^（）]*）', '', j[1:-1])): j = j[1:-1].rstrip('：:。')
    return re.sub('^原注：', '', j)

def bicim(t):
    """ünlem/soru işaretinden sonra cümle sürüyorsa tam genişlik boşluk"""
    t = re.sub(r'(?<=[！？])[ \t]+(?=\S)', '　', t)
    return re.sub(r'([！？])(?=[ぁ-んァ-ヶ一-龥々「『（〔])', r'\1　', t)

def derle(kod, D, eksik_izin=False):
    k = next(x for x in KITAPLAR if x['kod'] == kod)
    U = birimler(kod)
    kd = os.path.join(KOK, k['klasor'])
    P = [json.loads(l) for l in open(os.path.join(kd, kod + '.jsonl'))]
    F = json.load(open(os.path.join(kd, 'fihrist.json')))
    sayfa = collections.OrderedDict((p['sayfa'], []) for p in P)
    eksik = []; basja = {}
    cur = None
    def ekle(pg, t, yeni_par=True):
        t = bicim(t.strip('\n'))
        if t.strip(): sayfa[pg].append(t.strip())
    x = 0
    while x < len(U):
        u = U[x]; y = x + 1
        if u['tur'] == 'ayrac' or u['ref'] == ['*']:
            m = u['metin']; m = '＊　＊　＊' if u['tur'] == 'ayrac' else m
            m = re.sub(r'^\{\s*\(\*\)\s*:?', '〔＊：', m)
            ekle(u['sayfa'], m); x = y; continue
        if u['ref'] is None:
            t = D.coz(u['id'])
            if t is None: eksik.append(u['id']); t = '〔未訳 %s〕' % u['id']
            elif D.ham.get(u['id'], '').startswith('%KOPYA'):
                while y < len(U) and U[y]['ref'] == []: y += 1          # elle ayrılmış yapıştırma grubu (ref_duzelt.json)
                t = grup_yapistir(U[x:y], [t.replace('\n', '\n\n') if y > x + 1 else t])
        else:
            while y < len(U) and U[y]['ref'] == []: y += 1
            js = [D.coz(r) for r in u['ref']]
            if any(j is None for j in js): eksik.append(u['id']); t = '〔未訳 %s〕' % u['id']
            else: t = grup_yapistir(U[x:y], js)
        if u['tur'] == 'baslik': basja[(' '.join(norm(u['metin'])), u['sayfa'])] = PISARET.sub('', t)
        parts = re.split(r'\s*⟦P(\d+)⟧\s*', t)
        pg = u['sayfa']; ekle(pg, parts[0])
        for i in range(1, len(parts), 2):
            pg = int(parts[i]); ekle(pg, parts[i + 1])
        x = y
    # fihrist
    fja = []; gen = {n: j for (n, s), j in basja.items()}
    eksikbas = []
    for f in F:
        n = ' '.join(norm(f['baslik']))
        j = FJA.get('%s|%s|%s' % (kod, f['sayfa'], f['baslik'])) or FJA.get(f['baslik']) or basja.get((n, f['sayfa'])) or gen.get(n)
        if not j: eksikbas.append(f['baslik']); j = f['baslik']
        fja.append(baslik_sade(j))
    yol = []; FO = []; bol = {}; basl = collections.defaultdict(list)
    for f, j in zip(F, fja):
        yol = yol[:f['seviye']] + [j]
        FO.append({'baslik': j, 'sayfa': f['sayfa'], 'seviye': f['seviye'], 'yol': ' > '.join(yol), 'asil_baslik': f['baslik']})
        bol[f['sayfa']] = ' > '.join(yol); basl[f['sayfa']].append(j)
    if eksik and not eksik_izin: return eksik, eksikbas
    hd = os.path.join(KOK, 'japonca', k['klasor'])
    os.makedirs(os.path.join(hd, 'sayfalar'), exist_ok=True)
    son = ''; J = []; md = ['# %s\n' % KJA[kod]]
    for p in P:
        s = p['sayfa']; son = bol.get(s, son)
        m = '\n\n'.join(sayfa[s])
        r = {'kitap': KJA[kod], 'kitap_kodu': kod, 'sayfa': s, 'bolum': son, 'bu_sayfada_baslayan': basl.get(s, []), 'kaynak': p['kaynak'], 'metin': m}
        J.append(r)
        h = '書名：%s\nページ：%d\n章：%s\n' % (KJA[kod], s, son)
        if basl.get(s): h += 'このページで始まる章：%s\n' % ' ｜ '.join(basl[s])
        h += '原典：%s\n%s\n' % (p['kaynak'], '-' * 40)
        open(os.path.join(hd, 'sayfalar', '%04d.txt' % s), 'w', encoding='utf-8').write(h + m + '\n')
        md.append('## %dページ\n%s\n\n%s\n' % (s, ('*%s*' % son) if son else '', m))
    open(os.path.join(hd, kod + '.jsonl'), 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in J))
    open(os.path.join(hd, kod + '_tam.md'), 'w', encoding='utf-8').write('\n'.join(md))
    json.dump(FO, open(os.path.join(hd, 'fihrist.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return eksik, eksikbas

def main():
    D = Depo(); ek_bas = {}
    izin = '--eksikle' in sys.argv
    for kod in [a for a in sys.argv[1:] if not a.startswith('--')] or KODLAR:
        e, b = derle(kod, D, izin)
        ek_bas[kod] = b
        print('%-13s %s  çevrilmemiş başlık: %d' % (kod, 'DERLENDİ' if not e else 'eksik birim: %d (ör. %s)' % (len(e), e[:3]), len(b)))
    json.dump(ek_bas, open(os.path.join(CAL, 'eksik_basliklar.json'), 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__': main()
