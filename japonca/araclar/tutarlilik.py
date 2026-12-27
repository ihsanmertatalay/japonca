#!/usr/bin/env python3
"""Külliyat genelinde akide/edep/isim birliği taraması: yasak karşılıklar, ad çeşitleri, 神 kullanımı, salavat eksikleri."""
import re, sys, collections
from ortak import *
YASAK = ['神様','アラー','アッラー様','コーラン','マホメット','モハメット','回教','エホバ','天国','地獄','神々しい','御神','神さま','仏','成仏','菩薩','ゴッド','ラマダン','イスラム','ムスリマ','教祖','奇蹟','ヌルシー','ヌールスィー','スルタンアフメット','彼女（アッラー','アッラーは彼','ハディス','モーゼ','キリスト様','悪魔','崇拝す']
def main():
    D = Depo(); n = 0; C = collections.Counter(); O = collections.defaultdict(list); kami = collections.Counter(); sal = []; ad = collections.Counter()
    for k in KODLAR:
        for u in birimler(k):
            if u['ref'] is not None: continue
            t = D.coz(u['id'])
            if not t: continue
            n += 1; ts = AR_RUN.sub('', t)
            for y in YASAK:
                c = ts.count(y)
                if c: C[y] += c; O[y].append((u['id'], ts[max(0, ts.find(y) - 15):ts.find(y) + 20].replace('\n', ' ')))
            for m in re.finditer('.{0,4}(?<!精)神(?!経|秘|学|性|聖|話|殿|妙|権|童|格|髄|経).{0,4}', ts): kami[re.sub(r'\s', '', m.group(0))] += 1
            for m in re.finditer(r'サイード・ヌルス?[ィイシ]?ー?|ベディウ[ッ]?[ズザ][^、。）』「」（\s]{0,3}|リサーレ[^』、。\s]{0,6}', ts): ad[m.group(0)] += 1
            s = re.sub(r'\[Meali:.*?\]', '', u['metin'], flags=re.S)
            a = len(re.findall(r'A\.S\.M\.?|[Aa]leyhissalâtü ?[Vv]esselâm|[Ss]allallahü? ?[Aa]leyhi ?[Vv]esellem', s)); b = len(re.findall('祝福と平安|平安と祝福', ts))
            if a and b < a: sal.append((u['id'], a, b))
    print('birim', n); 
    for y, c in C.most_common(): print(y, c, O[y][:4])
    print('神:', kami.most_common(70)); print('ad:', ad.most_common(40)); print('salavat eksiği:', len(sal), sum(a - b for _, a, b in sal), sal[:25])
if __name__ == '__main__': main()
