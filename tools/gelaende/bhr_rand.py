# Bahrain: Wiese endet an den Absperrungen. Was dahinter lag (ausgefranste Reste der Farberkennung), wird Asphaltweg oder Sand.
# Aufruf nach bhr_hand.py: python3 tools/gelaende/bhr_rand.py <spiel.npz>
import json, sys, numpy as np
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
F = 'index.html'; t = open(F, encoding='utf8', newline='').read()
def lies(n):
    i = t.index('const ' + n + ' = ') + len(n) + 9; o, e = json.JSONDecoder().raw_decode(t[i:]); return o, i, i + e
q = np.load(sys.argv[1]); P = q['P']; H = q['H']; N = len(P); DS = 5390.2 / N; T = np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.hypot(*T.T)[:, None]; R = np.c_[-T[:, 1], T[:, 0]]
W, O, Z = lies('BHR_WAND')[0], lies('BHR_OFFEN')[0], lies('BHR_ZUG')[0]; L = [LineString(z) for z in Z if len(z) > 1]
for k, sg in ((0, -1), (1, 1)):
    a = np.array(W[k]); d = np.interp(np.arange(N) * DS, a[:, 0], a[:, 1]); Q = P + R * sg * d[:, None]; off = np.zeros(N, bool)
    for u, v in O[k]: off[int(u / DS):min(N, int(v / DS) + 1)] = True
    L += [LineString([Q[i], Q[(i + 1) % N]]) for i in range(N) if not (off[i] and off[(i + 1) % N])]
bahn = unary_union([Polygon([P[i] + R[i] * H[i], P[j] + R[j] * H[j], P[j] - R[j] * H[j], P[i] - R[i] * H[i]]).buffer(.05) for i in range(N) for j in [(i + 1) % N]])
for b in (.3, 1, 2, 3, 4):   # Fugen zwischen freien Zügen und festen Banden schließen
    B = unary_union(L).buffer(b, cap_style=1); g = box(*bahn.buffer(200).bounds).difference(B)
    g = [p for p in getattr(g, 'geoms', [g]) if p.intersection(bahn).area > 20]; innen = unary_union(g).buffer(b + .1).union(bahn); print(b, round(innen.area))
    if innen.area < 700000: break
else: sys.exit('Absperrung hat zu große Lücken')
fl, a0, a1 = lies('BHR_FL'); G = {k: unary_union([Polygon(p[0], p[1:]).buffer(0) for p in fl[k]]) for k in 'rhgw'}
raus = G['g'].difference(innen); weg, sand = [], []
for p in getattr(raus, 'geoms', [raus]): (weg if p.boundary.intersection(G['r'].buffer(.4)).length > .35 * p.length else sand).append(p)
print('Wiese hinter Banden', round(raus.area), 'davon Weg', round(sum(p.area for p in weg)))
G['g'] = G['g'].intersection(innen); aus = G['r'].union(unary_union(weg).buffer(.3)).difference(innen); aus = aus.buffer(4).buffer(-7).buffer(3)   # Spitzen und Buchten hinter den Banden glätten
G['r'] = G['r'].intersection(innen).union(aus.difference(innen.buffer(-.3))); G['w'] = G['w'].union(unary_union(sand).buffer(.3)).union(raus.buffer(.3)).difference(G['g'])
def liste(g):
    o = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.area < 1.5: continue
        p = p.simplify(.05); o.append([[[round(x, 2), round(z, 2)] for x, z in r.coords[:-1]] for r in [p.exterior, *[h for h in p.interiors if Polygon(h).area > 1]]])
    return o
for k in 'rgw': fl[k] = liste(G[k]); print(k, len(fl[k]), sum(len(r) for p in fl[k] for r in p))
open(F, 'w', encoding='utf8', newline='').write(t[:a0] + json.dumps(fl, separators=(',', ':')) + t[a1:])
