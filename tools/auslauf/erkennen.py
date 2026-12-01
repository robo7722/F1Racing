"""Auslaufzonen aus dem Luftbild erkennen (je 5 m Streckenlänge und Seite).

    python tools/auslauf/erkennen.py SPIEL_ORDNER schlüssel [--bild ordner] [--von s --bis s]

Querschnitt alle 0,5 m vom Fahrbahnrand bis 90 m hinaus; jedes Pixel bekommt eine Klasse:
  A = Asphalt/Beton (grau, wenig gesättigt)   K = Kies/Sand (beige)   G = Gras   B = Bäume/Gebüsch (dunkelgrün)
  X = Sonstiges (Dach, Tribüne, Wasser, sehr dunkle Schatten)
Die Farbe von Kies wird je Strecke an den OSM-Kiesflächen geeicht (sonst Standardwert).
Ergebnis: tools/auslauf/mess/<schlüssel>_lb.json mit Bändern je Station und Seite.
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from luftbild import Geo, mosaic, ll2px, HIER

Z = 18
OUT = 90.0


def rgb2lab(c):
    c = np.asarray(c, float) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    X = c @ M.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(X > 0.008856, np.cbrt(X), 7.787 * X + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


class Bild:
    def __init__(self, E, k):
        self.g = Geo(k)
        G = np.c_[E['PX'], E['PZ']]; RXZ = np.c_[E['RX'], E['RZ']]; HW = np.array(E['HW'])
        ref = np.vstack([G + RXZ * (HW + OUT + 5)[:, None], G - RXZ * (HW + OUT + 5)[:, None]])
        la, lo = self.g.ll(ref)
        img, (self.x0, self.y0) = mosaic(la, lo, Z, pad_px=20)
        self.A = np.asarray(img, np.float32)
        self.H, self.W = self.A.shape[:2]
        # Pixel je Meter
        la0, lo0 = self.g.ll(np.array([[0, 0], [10, 0]]))
        p0, p1 = ll2px(la0[0], lo0[0], Z), ll2px(la0[1], lo0[1], Z)
        self.ppm = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 10

    def px(self, X):
        la, lo = self.g.ll(X)
        n = 256 * 2 ** Z
        x = (lo + 180) / 360 * n
        s = np.sin(np.radians(la))
        y = (0.5 - np.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
        return x - self.x0, y - self.y0

    def rgb(self, X):
        x, y = self.px(X)
        xi = np.clip(np.round(x).astype(int), 1, self.W - 2); yi = np.clip(np.round(y).astype(int), 1, self.H - 2)
        acc = np.zeros((len(xi), 3), np.float32)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                acc += self.A[yi + dy, xi + dx]
        return acc / 9


def classify(rgb, grav_lab=None, road_lab=None):
    """Farbklassen: 0 Asphalt/Beton, 1 Kies/Erde, 2 Gras, 3 Bäume, 4 Sonstiges (Schatten, Wasser, bunte Dächer)"""
    lab = rgb2lab(rgb)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    chroma = np.hypot(a, b)
    cls = np.full(L.shape, 4, np.int8)
    cls[(chroma < 10) & (L >= 20)] = 0
    cls[(b > 4) & (a > -4) & (chroma >= 10) & (L >= 30)] = 1
    green = (a < -4) & (b > 2)
    cls[green & (L >= 40)] = 2
    cls[green & (L < 40)] = 3
    cls[(a < 1) & (b > 10) & (L < 50) & ~green] = 2   # schattiges / olivfarbenes Gras
    if road_lab is not None:   # gleiche Farbe wie die Fahrbahn: Asphalt-Auslauf (auch warm getönter, dunkler Belag wie in Bahrain)
        cls[(np.linalg.norm(lab - np.asarray(road_lab), axis=-1) < 11)] = 0
    if grav_lab is not None:   # geeichte Kiesfarbe: beige Pixel, die nicht dazu passen, sind trockenes Gras / Erde
        dg = np.linalg.norm(lab - np.asarray(grav_lab), axis=-1)
        cls[(cls == 1) & (dg > 14)] = 2
    return cls


def analyse(dirg, k, s0=None, s1=None):
    E = json.load(open(os.path.join(dirg, k + '.json')))
    B = Bild(E, k)
    N, DS = E['N'], E['DS']
    G = np.c_[E['PX'], E['PZ']]; RXZ = np.c_[E['RX'], E['RZ']]; HW = np.array(E['HW'])
    # Eichung: Kiesfarbe aus den OSM-Kiesflächen (Spielkoordinaten aus abgleich.py)
    m = json.load(open(os.path.join(HIER, 'mess', k + '.json')))
    grav = None
    sys.path.insert(0, HIER)
    import abgleich
    r = abgleich.analyse(dirg, k)
    SP = r['_geo']['SP']
    if SP:
        pts = []
        rng = np.random.default_rng(1)
        for P in SP:
            x0, z0, x1, z1 = P.bounds
            for _ in range(int(min(400, P.area / 4))):
                q = np.array([rng.uniform(x0, x1), rng.uniform(z0, z1)])
                from shapely.geometry import Point
                if P.buffer(-1.5).contains(Point(*q)):
                    pts.append(q)
        if len(pts) > 50:
            lab = rgb2lab(B.rgb(np.array(pts)))
            # nur beige Kandidaten (Bäume/Schatten in falsch gezeichneten Flächen ausblenden)
            ok = (lab[:, 2] > 4) & (lab[:, 1] > -6) & (lab[:, 0] > 40)
            if ok.sum() > 30:
                grav = np.median(lab[ok], 0)
    geeicht = grav is not None
    if grav is None:
        grav = np.array([68.0, 4.0, 18.0])
    road = np.median(rgb2lab(B.rgb(G[::10])), 0)
    idx = range(N) if s0 is None else sorted({int(x / DS) % N for x in np.arange(s0, s1, DS)})
    st = []
    step = 0.5
    offs = np.arange(0.4, OUT, step)
    for q in range(int(E['L'] // 5)):
        i = int(round(q * 5 / DS)) % N
        if s0 is not None and i not in idx:
            continue
        row = {'s': q * 5, 'i': i}
        for sd, nm in ((-1, 'L'), (1, 'R')):
            X = G[i] + RXZ[i] * (sd * (HW[i] + offs))[:, None]
            c = classify(B.rgb(X), grav if geeicht else None, road)
            row[nm] = ''.join('AKGBX'[v] for v in c)
        st.append(row)
    res = {'k': k, 'geeicht': geeicht, 'grav': grav.tolist(), 'road': road.tolist(), 'step': step, 'off0': 0.4, 'st': st}
    json.dump(res, open(os.path.join(HIER, 'mess', k + '_lb.json'), 'w'))
    return res, B, E


def zeichnen(res, B, E, f, s0, s1):
    """Klassen als farbige Punkte aufs Luftbild (Prüfung der Erkennung)"""
    N, DS = E['N'], E['DS']
    G = np.c_[E['PX'], E['PZ']]; RXZ = np.c_[E['RX'], E['RZ']]; HW = np.array(E['HW'])
    sel = [r for r in res['st'] if s0 <= r['s'] <= s1]
    ii = np.array([r['i'] for r in sel])
    X = np.vstack([G[ii] + RXZ[ii] * ((HW[ii] + OUT) * sg)[:, None] for sg in (-1, 1)])
    x, y = B.px(X)
    x0, x1, y0, y1 = int(max(0, x.min() - 30)), int(min(B.W, x.max() + 30)), int(max(0, y.min() - 30)), int(min(B.H, y.max() + 30))
    img = Image.fromarray(B.A[y0:y1, x0:x1].astype(np.uint8))
    dr = ImageDraw.Draw(img, 'RGBA')
    col = {'A': (90, 90, 255, 200), 'K': (255, 200, 0, 220), 'G': (0, 255, 0, 120), 'B': (0, 90, 0, 160), 'X': (255, 0, 255, 160)}
    for r in sel[::2]:
        i = r['i']
        for sd, nm in ((-1, 'L'), (1, 'R')):
            s = r[nm]
            for k2 in range(0, len(s), 2):
                o = HW[i] + res['off0'] + k2 * res['step']
                px, py = B.px((G[i] + RXZ[i] * sd * o)[None])
                dr.rectangle([px[0] - x0 - 1, py[0] - y0 - 1, px[0] - x0 + 1, py[0] - y0 + 1], fill=col[s[k2]])
    img.save(f, quality=88)


if __name__ == '__main__':
    a = sys.argv
    opt = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    dirg, k = a[1], a[2]
    s0, s1 = opt('--von'), opt('--bis')
    res, B, E = analyse(dirg, k)
    print(k, 'Kiesfarbe', np.round(res['grav'], 1), 'Fahrbahn', np.round(res['road'], 1), 'px/m', round(B.ppm, 2))
    if opt('--bild'):
        os.makedirs(opt('--bild'), exist_ok=True)
        s0 = float(s0 or 0); s1 = float(s1 or E['L'])
        f = os.path.join(opt('--bild'), f'{k}_klassen_{int(s0)}_{int(s1)}.jpg'); zeichnen(res, B, E, f, s0, s1); print(f)
