"""Ortak yardımcılar: birimler, parçalar, çeviri dosyaları, yer tutucular."""
import json, os, re, glob, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from birim_olustur import KOK, AR, norm
CAL = os.path.join(KOK, 'japonca', 'calisma')
P_BIRIM, P_PARCA, P_CEV, P_DUZ = (os.path.join(CAL, x) for x in ('birimler', 'parcalar', 'ceviri', 'duzeltme'))
KITAPLAR = json.load(open(os.path.join(KOK, 'kitaplar.json')))
KODLAR = [k['kod'] for k in KITAPLAR]
ADLAR = {k['kod']: k['ad'] for k in KITAPLAR}
AR_RUN = re.compile(r'[﴿%s](?:[%s\s﴿﴾٭،؟,.…\-:]*[%s﴾])?' % (AR, AR, AR))
MEAL = re.compile(r'\[Meali:.*?\](?=\s|$|[,.;:!?)}"”»\'’]|⟦)')
PISARET = re.compile(r'\s*⟦P(\d+)⟧\s*')

# Arapçası farklı olduğu için otomatik eşlemesi elle değiştirilen birimler: {id: [yeni ref] | null (kendi çevirisi var)}
_RD = os.path.join(CAL, 'ref_duzelt.json')
REF_DUZELT = json.load(open(_RD, encoding='utf-8')) if os.path.exists(_RD) else {}
def birimler(kod):
    U = [json.loads(l) for l in open(os.path.join(P_BIRIM, kod + '.jsonl'))]
    for u in U:
        if u['id'] in REF_DUZELT: u['ref'] = REF_DUZELT[u['id']]
    return U

def ayikla(metin):
    """Arapça ibareleri ⟦A#: …⟧ yapar; (işaretli metin, arapça listesi) döner"""
    L = []
    parca = []
    son = 0
    for m in MEAL.finditer(metin):
        parca.append((metin[son:m.start()], False)); parca.append((m.group(0), True)); son = m.end()
    parca.append((metin[son:], False))
    out = ''
    for t, meal in parca:
        if meal: out += t; continue
        def f(m):
            s = m.group(0)
            L.append(s.strip())
            return '⟦A%d: %s⟧' % (len(L), s.strip())
        out += AR_RUN.sub(f, t)
    return out, L

def oku_ceviri(yol):
    """@@ no blokları → {no: metin}"""
    d = collections.OrderedDict()
    if not os.path.exists(yol): return d
    no = None
    for l in open(yol, encoding='utf-8'):
        m = re.match(r'^@@\s*(\d+)\s*$', l)
        if m: no = int(m.group(1)); d[no] = []; continue
        if no is not None: d[no].append(l.rstrip('\n'))
    return collections.OrderedDict((k, '\n'.join(v).strip()) for k, v in d.items())

class Depo:
    """tüm çevirilerin birleşik görünümü"""
    def __init__(s):
        s.ham = {}
        for dizin in (P_CEV, P_DUZ):
            for f in sorted(glob.glob(os.path.join(dizin, '*.txt'))):
                kod = os.path.basename(f).rsplit('_', 1)[0]
                for no, t in oku_ceviri(f).items(): s.ham['%s:%05d' % (kod, no)] = t
        s.kaynak = {}
        for k in KODLAR:
            if os.path.exists(os.path.join(P_BIRIM, k + '.jsonl')):
                for u in birimler(k): s.kaynak[u['id']] = u
    def coz(s, uid, derin=0):
        """birimin nihai çevirisi (Arapçalar yerinde, ⟦P⟧ işaretli) veya None"""
        t = s.ham.get(uid)
        if t is None or derin > 4: return None
        if t.startswith('%KOPYA'):
            sat = t.split('\n')
            parca = []
            for h in sat[0].split()[1:]:
                p = s.coz(h, derin + 1)
                if p is None: return None
                parca.append(PISARET.sub('', p))
            r = '\n'.join(parca)
            for x in sat[1:]:
                m = re.match(r'^%DEGISTIR (.*?) ⇒ ?(.*)$', x)
                if m:
                    if m.group(1) not in r: raise ValueError('%s: DEGISTIR bulunamadı: %s' % (uid, m.group(1)))
                    r = r.replace(m.group(1), m.group(2), 1)
                elif x.strip(): raise ValueError('%s: bilinmeyen yönerge %s' % (uid, x))
            return r
        _, L = ayikla(s.kaynak[uid]['metin'])
        def f(m):
            i = int(m.group(1))
            return L[i - 1] if 0 < i <= len(L) else m.group(0)
        return re.sub(r'⟦A(\d+)⟧', f, t)
