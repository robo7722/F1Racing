"""Streckenrand des Spiels mit OpenStreetMap vergleichen und echte Auslaufzonen/Absperrungen messen.

    python tools/auslauf/abgleich.py SPIEL_ORDNER [schlüssel …] [--bild ordner] [--js datei]

SPIEL_ORDNER: Export aus tools/auslauf/export.js (Mittellinie, HW, WL/WR … je Abschnitt).
OSM-Daten:    tools/auslauf/osm/<schlüssel>.json (tools/auslauf/osm_holen.py).

Ablauf je Strecke
1. OSM in Meter umrechnen (x = Osten, z = Süden wie im Spiel).
2. Spiel-Mittellinie per ICP (Drehung, Verschiebung, Maßstab) auf die OSM-Rennstrecke legen.
3. Je 5 m Streckenlänge und Seite: Strahl quer zur Fahrtrichtung -> erste Absperrung (Mauer, Zaun,
   Leitplanke), Kiesbett (natural=sand/shingle …) und asphaltierte Fläche (area:highway, area=yes).
4. Ausgabe: Kennzahlen (Abweichung Spiel <-> echt), optional Vergleichsbilder und JS-Daten (EDGE_REAL).
"""
import json, math, os, sys
import numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import LineString, Polygon, Point
from shapely.strtree import STRtree
from shapely.prepared import prep

HIER = os.path.dirname(os.path.abspath(__file__))
STEP = 5.0          # Abstand der Messstationen (m)
MAXR = 85           # weiteste gemessene Absperrung ab Fahrbahnrand (m); darüber = "keine Absperrung"
BARRIER = {'wall', 'fence', 'guard_rail', 'jersey_barrier', 'retaining_wall', 'concrete_barrier', 'tyres', 'tire_barrier', 'crash_barrier', 'railing'}
SAND = {'sand', 'shingle', 'scree', 'gravel', 'bare_rock'}


def proj(ort):
    la0, lo0 = ort[0], ort[1]
    kx, kz = 111320 * math.cos(math.radians(la0)), 110540
    return lambda g: np.array([[(lo - lo0) * kx, -(la - la0) * kz] for la, lo in g])


def dens(P, d=2.0):
    out = []
    for a, b in zip(P[:-1], P[1:]):
        n = max(1, int(np.hypot(*(b - a)) / d))
        for k in range(n):
            out.append(a + (b - a) * k / n)
    out.append(P[-1])
    return np.array(out)


def umeyama(A, B, scale=True):
    """B ≈ s R A + t"""
    ma, mb = A.mean(0), B.mean(0)
    a, b = A - ma, B - mb
    U, S, Vt = np.linalg.svd(b.T @ a / len(A))
    D = np.eye(2)
    if np.linalg.det(U @ Vt) < 0:
        D[1, 1] = -1
    R = U @ D @ Vt
    s = (S * np.diag(D)).sum() / (a ** 2).sum() * len(A) if scale else 1.0
    return s, R, mb - s * R @ ma


def align(G, race):
    """G: Spiel-Mittellinie (n×2), race: OSM-Rennstreckenpunkte. Liefert Transformation Spiel -> OSM."""
    tree = cKDTree(race)
    Gs = G[::5]
    best = None
    c0 = race.mean(0) - Gs.mean(0)
    for ang in np.radians(np.arange(-6, 7, 3)):
        R = np.array([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]])
        Gr = Gs @ R.T
        for dx in range(-600, 601, 40):
            for dz in range(-600, 601, 40):
                t = c0 + np.array([dx, dz]) + Gs.mean(0) - Gr.mean(0)
                d, _ = tree.query(Gr + t)
                sc = np.minimum(d, 40).mean()
                if best is None or sc < best[0]:
                    best = (sc, 1.0, R, t)
    _, s, R, t = best
    for it in range(40):
        Q = s * G @ R.T + t
        d, j = tree.query(Q)
        thr = max(4.0, np.percentile(d, 80))
        m = d < thr
        s, R, t = umeyama(G[m], race[j[m]], scale=True)
    Q = s * G @ R.T + t
    d, _ = tree.query(Q)
    return s, R, t, d


def load(dirg, k):
    E = json.load(open(os.path.join(dirg, k + '.json')))
    O = json.load(open(os.path.join(HIER, 'osm', k + '.json')))
    return E, O


def analyse(dirg, k):
    E, O = load(dirg, k)
    P = proj(O['ort'])
    N, DS = E['N'], E['DS']
    G = np.c_[E['PX'], E['PZ']]
    RXZ = np.c_[E['RX'], E['RZ']]
    HW = np.array(E['HW']); WL = np.array(E['WL']); WR = np.array(E['WR'])
    race, bars, sand, asph = [], [], [], []
    for e in O['el']:
        t, g = e['t'], P(e['g'])
        if len(g) < 2:
            continue
        closed = len(g) > 3 and np.allclose(g[0], g[-1])
        if t.get('highway') == 'raceway' and t.get('raceway') not in ('pit_lane',) and 'pit' not in t.get('name', '').lower() and t.get('area') != 'yes':
            race.append(g)
        if t.get('barrier') in BARRIER:
            bars.append((g, t.get('barrier')))
        if closed and (t.get('natural') in SAND or t.get('surface') in ('gravel', 'fine_gravel', 'sand', 'pebblestone') or t.get('landuse') == 'gravel'):
            sand.append(g)
        if closed and (t.get('area:highway') or (t.get('area') == 'yes' and t.get('surface') in ('asphalt', 'paved', 'concrete')) or (t.get('highway') == 'raceway' and t.get('area') == 'yes')):
            asph.append(g)
    RP = np.vstack([dens(r) for r in race])
    s, R, t, dres = align(G, RP)
    # OSM -> Spiel: inverse Transformation
    Ri = R.T / s
    inv = lambda X: (X - t) @ Ri.T
    bars = [(inv(g), ty) for g, ty in bars]
    sand = [inv(g) for g in sand]
    asph = [inv(g) for g in asph]
    raceG = [inv(r) for r in race]
    BL = [LineString(g) for g, _ in bars]
    btree = STRtree(BL) if BL else None
    SP = [Polygon(g).buffer(0) for g in sand]
    SP = [p for p in SP if p.area > 30]
    stree = STRtree(SP) if SP else None
    AP = [Polygon(g).buffer(0) for g in asph]
    AP = [p for p in AP if p.area > 30]
    atree = STRtree(AP) if AP else None
    # andere Streckenäste (für "Strahl kreuzt die Strecke")
    gtree = cKDTree(G)
    ns = int(E['L'] // STEP)
    res = {'k': k, 'N': N, 'DS': DS, 'L': E['L'], 'scale': s, 't': [float(t[0]), float(t[1])], 'rot': math.degrees(math.atan2(R[1, 0], R[0, 0])), 'fit_med': float(np.median(dres)), 'fit_p90': float(np.percentile(dres, 90)),
           'nbars': len(BL), 'nsand': len(SP), 'nasph': len(AP), 'st': []}
    for q in range(ns):
        i = int(round(q * STEP / DS)) % N
        row = {'s': q * STEP, 'i': i, 'hw': float(HW[i]), 'game': [float(WL[i]), float(WR[i])], 'k': float(E['KS'][i])}
        for sd, nm in ((-1, 'L'), (1, 'R')):
            o0 = HW[i]
            p0 = G[i]
            r = RXZ[i] * sd
            # Strahl begrenzen: nicht über einen anderen Streckenast hinaus (Mitte dazwischen)
            lim = o0 + MAXR
            for o in np.arange(o0 + 1, o0 + MAXR, 1.0):
                d, j = gtree.query(p0 + r * o)
                dj = min(abs(j - i), N - abs(j - i)) * DS
                if dj > 40 and d < HW[j] + 1.0:
                    lim = max(o0 + 1, (o + o0) / 2 if d < 1 else o - HW[j] - 1); break
            ray = LineString([p0 + r * (o0 + 0.3), p0 + r * lim])
            wall, wty = None, None
            if btree is not None:
                for bi in btree.query(ray):
                    x = ray.intersection(BL[bi])
                    if x.is_empty:
                        continue
                    pts = [x] if x.geom_type == 'Point' else list(getattr(x, 'geoms', [])) or [Point(x.coords[0])]
                    for pp in pts:
                        dd = float(np.dot(np.array(pp.coords[0]) - p0, r))
                        if wall is None or dd < wall:
                            wall, wty = dd, bars[bi][1]
            end = wall if wall is not None else lim
            # Oberflächen entlang des Strahls (1 m Schritte)
            gin, gout, aout = 0.0, 0.0, 0.0
            for o in np.arange(o0 + 0.5, end - 0.3, 1.0):
                pt = Point(*(p0 + r * o))
                if stree is not None and any(SP[j].contains(pt) for j in stree.query(pt)):
                    if not gin:
                        gin = o
                    gout = o + 0.5
                elif atree is not None and any(AP[j].contains(pt) for j in atree.query(pt)):
                    if not gin:
                        aout = o + 0.5
            row[nm] = {'wall': wall, 'wty': wty, 'lim': lim, 'gin': gin, 'gout': gout, 'aout': aout}
        res['st'].append(row)
    res['_geo'] = {'G': G, 'RXZ': RXZ, 'HW': HW, 'WL': WL, 'WR': WR, 'bars': bars, 'SP': SP, 'AP': AP, 'race': raceG}
    return res


def bild(r, f, s0=None, s1=None, extra=None):
    """Vergleichsbild: grau = Fahrbahn, rot = Absperrung im Spiel, blau = Absperrung echt (OSM), ocker = Kiesbett echt, hellgrau = Asphaltfläche echt, grün = neue Absperrung."""
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    g = r['_geo']; G, RXZ, HW = g['G'], g['RXZ'], g['HW']; N = len(G); DS = r['DS']
    idx = np.arange(N) if s0 is None else np.array([int(x / DS) % N for x in np.arange(s0, s1, DS)])
    fig, ax = plt.subplots(figsize=(12, 12), dpi=90)
    sel = G[idx]; pad = 90
    x0, x1, z0, z1 = sel[:, 0].min() - pad, sel[:, 0].max() + pad, sel[:, 1].min() - pad, sel[:, 1].max() + pad
    for P in g['SP']:
        if P.geom_type == 'Polygon': xs, zs = P.exterior.xy; ax.fill(xs, zs, color='#d9b26a', alpha=.8, lw=0)
        else:
            for q in P.geoms: xs, zs = q.exterior.xy; ax.fill(xs, zs, color='#d9b26a', alpha=.8, lw=0)
    for P in g['AP']:
        for q in ([P] if P.geom_type == 'Polygon' else P.geoms): xs, zs = q.exterior.xy; ax.fill(xs, zs, color='#bbbbbb', alpha=.6, lw=0)
    L = G - RXZ * HW[:, None]; R = G + RXZ * HW[:, None]
    for A in (L, R): ax.plot(A[:, 0], A[:, 1], color='#333', lw=.8)
    for W, sg in ((g['WL'], -1), (g['WR'], 1)):
        A = G + RXZ * (sg * W)[:, None]; ax.plot(A[:, 0], A[:, 1], color='red', lw=1.2, alpha=.8)
    if extra is not None:
        for W, sg in ((extra[0], -1), (extra[1], 1)):
            A = G + RXZ * (sg * W)[:, None]; ax.plot(A[:, 0], A[:, 1], color='#0a0', lw=1.4)
    for b, ty in g['bars']:
        ax.plot(b[:, 0], b[:, 1], color='blue', lw=1, alpha=.7)
    for k in range(0, N, int(100 / DS)):
        ax.text(G[k, 0], G[k, 1], str(int(k * DS)), fontsize=7)
    ax.set_xlim(x0, x1); ax.set_ylim(z1, z0); ax.set_aspect('equal'); ax.set_title(f"{r['k']}  rot = Spiel  blau = echte Absperrung (OSM)  ocker = Kies  grau = Asphaltfläche")
    fig.tight_layout(); fig.savefig(f); plt.close(fig)


def stats(r):
    st = r['st']
    cov = [sum(1 for x in st if x[nm]['wall'] is not None) / len(st) for nm in 'LR']
    gr = [sum(1 for x in st if x[nm]['gout']) / len(st) for nm in 'LR']
    return cov, gr


if __name__ == '__main__':
    dirg = sys.argv[1]
    keys = [a for j, a in enumerate(sys.argv[2:], 2) if not a.startswith('--') and not sys.argv[j - 1].startswith('--')]
    os.makedirs(os.path.join(HIER, 'mess'), exist_ok=True)
    for k in keys:
        r = analyse(dirg, k)
        geo = r.pop('_geo'); json.dump(r, open(os.path.join(HIER, 'mess', k + '.json'), 'w')); r['_geo'] = geo
        if '--bild' in sys.argv:
            d = sys.argv[sys.argv.index('--bild') + 1]; os.makedirs(d, exist_ok=True); bild(r, os.path.join(d, k + '.png'))
        cov, gr = stats(r)
        print(f"{k:6s} Passung median {r['fit_med']:.1f} m p90 {r['fit_p90']:.1f} m Maßstab {r['scale']:.3f} Drehung {r['rot']:+.1f}°  Absperrung gefunden L {cov[0]:.0%} R {cov[1]:.0%}  Kies L {gr[0]:.0%} R {gr[1]:.0%}  (OSM: {r['nbars']} Absperrungen, {r['nsand']} Kiesflächen, {r['nasph']} Asphaltflächen)", flush=True)
