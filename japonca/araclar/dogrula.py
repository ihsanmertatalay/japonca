#!/usr/bin/env python3
"""Çeviri parçasını denetler. Kullanım: dogrula.py <parça> (ör. sozler_001). Hata yoksa 'TAMAM' yazar."""
import sys, os, re, json
from ortak import *
YASAK = ['神様', '天主', 'ゴッド', 'コーラン', '予言者', 'イスラム教', '回教', 'マホメット', 'モハメッド', 'アラー', '悪魔', '成仏', '極楽', '涅槃', '業報', 'Meali', '唯一神教']
def denetle(parca, sessiz=False):
    kod, n = parca.rsplit('_', 1)
    U = birimler(kod); istenen = set(json.load(open(os.path.join(P_PARCA, parca + '.json'))))
    C = oku_ceviri(os.path.join(P_CEV, parca + '.txt'))
    D = oku_ceviri(os.path.join(P_DUZ, parca + '.txt'))
    H, B = [], []
    bek = {int(u['id'].split(':')[1]): u for u in U if int(u['id'].split(':')[1]) in istenen}
    for x in list(C) + list(D):
        if x not in bek: H.append('@@ %d: bu parçada çevrilecek böyle bir birim yok' % x)
    C.update(D)
    for no, u in bek.items():
        t = C.get(no)
        if not t: H.append('@@ %d: ÇEVİRİ EKSİK' % no); continue
        if t.startswith('%KOPYA'): 
            bad = [s for s in t.split('\n')[1:] if s.strip() and not re.match(r'^%DEGISTIR .+ ⇒', s)]
            if bad: H.append('@@ %d: hatalı yönerge: %s' % (no, bad[0]))
            continue
        kay, L = ayikla(u['metin'])
        var = [int(x) for x in re.findall(r'⟦A(\d+)⟧', t)]
        if sorted(var) != list(range(1, len(L) + 1)): H.append('@@ %d: Arapça yer tutucuları uyuşmuyor: beklenen A1..A%d, bulunan %s' % (no, len(L), var))
        if re.findall(r'⟦P(\d+)⟧', kay) != re.findall(r'⟦P(\d+)⟧', t): H.append('@@ %d: sayfa işaretleri uyuşmuyor: %s / %s' % (no, re.findall(r'⟦P(\d+)⟧', kay), re.findall(r'⟦P(\d+)⟧', t)))
        art = re.sub(r'⟦[AP]\d+⟧', '', t)
        if '⟦' in art or '⟧' in art: H.append('@@ %d: bozuk ⟦⟧ işareti' % no)
        if re.search('[%s]' % AR, art): H.append('@@ %d: çeviriye Arap harfi yazılmış (⟦A#⟧ kullan)' % no)
        if re.search('[ğışĞİŞ]', art): H.append('@@ %d: Türkçe harf kalmış: %s' % (no, re.search('.{0,12}[ğışĞİŞ].{0,12}', art).group(0)))
        for y in YASAK:
            if y in art: H.append('@@ %d: yasak ifade: %s' % (no, y))
        km = len(re.sub(r'\[Meali:.*?\]|⟦[^⟧]*⟧', '', kay)); kt = len(kay)
        jl = len(re.sub(r'［.*?］', '', art, flags=re.S))
        if km > 150 and jl < km * .33: H.append('@@ %d: çeviri kaynağa göre çok kısa (%d/%d) – atlama olabilir' % (no, jl, km))
        if kt > 200 and len(art) > kt * 1.6: B.append('@@ %d: çeviri çok uzun (%d/%d)' % (no, len(art), kt))
        if re.search(r'[,;!?()](?![0-9])', re.sub(r'[A-Za-z][^ ]*|\d[\d,:.\-]*', '', art)): B.append('@@ %d: yarım genişlikte noktalama var' % no)
        kot = [c for c in art if ord(c) > 0x2e80 and not _jis(c)]
        if kot: H.append('@@ %d: Japonca olmayan (muhtemelen Çince) karakter: %s' % (no, ''.join(sorted(set(kot)))))
    if not sessiz:
        for x in H: print('HATA ', x)
        for x in B[:30]: print('UYARI', x)
        print('TAMAM' if not H else '%d hata' % len(H), '(%d birim)' % len(bek))
    return H
def _jis(c):
    try: c.encode('euc_jis_2004'); return True
    except UnicodeEncodeError: return c in '〜～−–—⁉‼'
if __name__ == '__main__': sys.exit(1 if denetle(sys.argv[1]) else 0)
