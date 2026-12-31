# python3 -I osmhaus.py <map.osm>: Monaco-Häuser aus OpenStreetMap (ODbL) in Spielkoordinaten
import json, sys, re, xml.etree.ElementTree as E
import numpy as np
r = E.parse(sys.argv[1]).getroot(); n = {x.get('id'): (float(x.get('lon')), float(x.get('lat'))) for x in r.iter('node')}
t = open('../../../index.html').read(); i = t.index('MC_OSM = {') + 9; o, _ = json.JSONDecoder().raw_decode(t[i:])
w = {x.get('id'): x for x in r.iter('way')}; A = []; B = []
for b in o['b']:
    x = w.get(str(b['id']))
    if x is None: continue
    p = [n[q.get('ref')] for q in x.iter('nd')][:-1]
    if len(p) not in (len(b['r']), len(b['r']) - 1): continue
    for (lo, la), g in zip(p, b['r']): A.append([(lo - 7.4256) * 80000, (la - 43.737) * 110574, 1]); B.append(g)
M, *_ = np.linalg.lstsq(np.array(A), np.array(B), rcond=None); print(len(A), M.round(3).tolist(), abs(np.array(A) @ M - B).max())
out = []
def zahl(s):
    m = re.match(r'[\d.]+', s or ''); return float(m[0]) if m else 0
def rein(ids, tg):
    p = np.array([[(n[q][0] - 7.4256) * 80000, (n[q][1] - 43.737) * 110574, 1] for q in ids[:-1] if q in n]) @ M
    if len(p) > 2: out.append([p.round(1).tolist(), zahl(tg.get('height')), zahl(tg.get('building:levels'))])
for x in w.values():
    tg = {q.get('k'): q.get('v') for q in x.iter('tag')}
    if 'building' in tg and tg.get('location') != 'underground': rein([q.get('ref') for q in x.iter('nd')], tg)
for x in r.iter('relation'):
    tg = {q.get('k'): q.get('v') for q in x.iter('tag')}
    if 'building' in tg:
        for m in x.iter('member'):
            if m.get('role') == 'outer' and m.get('ref') in w: rein([q.get('ref') for q in w[m.get('ref')].iter('nd')], tg)
json.dump(out, open('h_mc.json', 'w')); print(len(out), sum(1 for q in out if q[1] or q[2]))
