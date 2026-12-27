#!/usr/bin/env python3
"""İş akışı günlüklerindeki yeni terim önerilerini terimler.tsv'ye ekler (mevcut anahtarlara dokunmaz)."""
import sys, json, re, collections
from ortak import *
yol = os.path.join(KOK, 'japonca', 'terimler.tsv')
var = set()
for l in open(yol, encoding='utf-8'):
    if not l.startswith('#') and l.strip(): var |= {' '.join(norm(k)) for k in l.split('\t')[0].split('|')}
C = collections.OrderedDict()
for f in sys.argv[1:]:
    for l in open(f):
        x = json.loads(l)
        r = x.get('result')
        if x.get('type') != 'result' or not isinstance(r, dict): continue
        agir = 2 if 'terim_onerileri' in r else 1      # editörün önerisi ağır basar
        for t in r.get('yeni_terimler', []) + r.get('terim_onerileri', []):
            tr, ja = t['tr'], t['ja'].strip()
            nt = ' '.join(re.findall(r'\((.*?)\)', tr)); tr = re.sub(r'\(.*?\)', '', tr)
            if '/' in tr or len(ja) > 60 or not ja: continue
            k = ' '.join(norm(tr))
            if len(k) < 4 or k in var or len(k.split()) > 5: continue
            C.setdefault(k, []).append((agir, ja, nt))
with open(yol, 'a', encoding='utf-8') as g:
    for k, v in C.items():
        say = collections.Counter()
        for a, ja, nt in v: say[ja] += a
        if sum(say.values()) < 3: continue
        ja = say.most_common(1)[0][0]; nt = next((n for a, j, n in v if j == ja and n), '')
        g.write('%s\t%s%s\n' % (k, ja, ('\t' + nt) if nt else ''))
print(len(C), 'aday tarandı')
