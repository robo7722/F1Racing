"""Luftbild (Esri World Imagery) mit dem Streckenrand des Spiels überlagern.

    python tools/auslauf/luftbild.py SPIEL_ORDNER schlüssel [--z 17] [--aus ordner] [--von s --bis s] [--edge datei.json]

Braucht die Passung aus tools/auslauf/abgleich.py (tools/auslauf/mess/<schlüssel>.json: Maßstab, Drehung, Verschiebung).
Kachel-Zwischenspeicher: $AUSLAUF_CACHE (Standard: ~/.cache/auslauf-kacheln) – nicht ins Repo.
Farben: weiß = Fahrbahnrand, rot = Absperrung im Spiel, gelb = Kiesbett im Spiel, grün = Absperrung neu (falls --edge).
"""
import io, json, math, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('AUSLAUF_CACHE', os.path.expanduser('~/.cache/auslauf-kacheln'))
URL = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'


def tile(z, x, y):
    f = os.path.join(CACHE, str(z), f'{x}_{y}.jpg')
    if os.path.exists(f):
        return f
    os.makedirs(os.path.dirname(f), exist_ok=True)
    for v in range(4):
        try:
            d = urllib.request.urlopen(urllib.request.Request(URL.format(z=z, x=x, y=y), headers={'User-Agent': 'f1racing-auslauf/1.0'}), timeout=30).read()
            open(f, 'wb').write(d)
            return f
        except Exception:
            time.sleep(2 + 3 * v)
    return None


def ll2px(la, lo, z):
    n = 256 * 2 ** z
    x = (lo + 180) / 360 * n
    s = math.sin(math.radians(la))
    y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y


class Geo:
    """Spielkoordinaten (x, z) <-> Breite/Länge über die Passung aus abgleich.py"""
    def __init__(self, k):
        m = json.load(open(os.path.join(HIER, 'mess', k + '.json')))
        self.s, self.t = m['scale'], np.array(m['t'])
        a = math.radians(m['rot']); self.R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        O = json.load(open(os.path.join(HIER, 'osm', k + '.json')))
        self.la0, self.lo0 = O['ort'][0], O['ort'][1]
        self.kx, self.kz = 111320 * math.cos(math.radians(self.la0)), 110540

    def ll(self, X):
        Q = self.s * np.asarray(X) @ self.R.T + self.t
        return self.la0 - Q[:, 1] / self.kz, self.lo0 + Q[:, 0] / self.kx


def mosaic(lat, lon, z, pad_px=40):
    xs, ys = zip(*[ll2px(a, b, z) for a, b in zip(lat, lon)])
    x0, x1, y0, y1 = min(xs) - pad_px, max(xs) + pad_px, min(ys) - pad_px, max(ys) + pad_px
    tx0, tx1, ty0, ty1 = int(x0 // 256), int(x1 // 256), int(y0 // 256), int(y1 // 256)
    jobs = [(z, tx, ty) for tx in range(tx0, tx1 + 1) for ty in range(ty0, ty1 + 1)]
    with ThreadPoolExecutor(8) as ex:
        files = list(ex.map(lambda j: tile(*j), jobs))
    img = Image.new('RGB', ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
    for (z_, tx, ty), f in zip(jobs, files):
        if f:
            try:
                img.paste(Image.open(f).convert('RGB'), ((tx - tx0) * 256, (ty - ty0) * 256))
            except Exception:
                pass
    ox, oy = tx0 * 256, ty0 * 256
    img = img.crop((int(x0 - ox), int(y0 - oy), int(x1 - ox), int(y1 - oy)))
    return img, (x0, y0)


def overlay(E, k, z=17, s0=None, s1=None, new=None, f=None, flaechen=None, nur_rand=False, alt=True, marken=None):
    g = Geo(k)
    N, DS = E['N'], E['DS']
    G = np.c_[E['PX'], E['PZ']]; RXZ = np.c_[E['RX'], E['RZ']]; HW = np.array(E['HW'])
    idx = np.arange(N) if s0 is None else np.array(sorted({int(x / DS) % N for x in np.arange(s0, s1, DS)}))
    WL, WR = np.array(E['WL']), np.array(E['WR'])
    ref = np.vstack([G[idx] + RXZ[idx] * (sg * W[idx])[:, None] for W, sg in ((WL, -1), (WR, 1))] + [G[idx]])
    lat, lon = g.ll(ref)
    img, (x0, y0) = mosaic(lat, lon, z, pad_px=60)
    dr = ImageDraw.Draw(img, 'RGBA')
    def px(X):
        la, lo = g.ll(X)
        return [(a - x0, b - y0) for a, b in (ll2px(p, q, z) for p, q in zip(la, lo))]
    # zusammenhängende Abschnitte zeichnen
    runs = np.split(idx, np.where(np.diff(idx) != 1)[0] + 1)
    for run in runs:
        if len(run) < 2:
            continue
        for sg in (-1, 1):
            dr.line(px(G[run] + RXZ[run] * (sg * HW[run])[:, None]), fill=(255, 255, 255, 200), width=1)
        GR = (np.array(E['GRL']), np.array(E['GRR']))
        for W, sg, gr in (() if nur_rand or not alt else ((WL, -1, GR[0]), (WR, 1, GR[1]))):
            P = px(G[run] + RXZ[run] * (sg * W[run])[:, None])
            for a in range(len(run) - 1):
                c = (255, 40, 40, 230) if not (E['NW'][run[a]] & (1 if sg < 0 else 2)) else (255, 140, 140, 120)
                dr.line([P[a], P[a + 1]], fill=c, width=2)
            # Kies im Spiel: gelbe Punkte zwischen Fahrbahnrand und Absperrung
            for a in range(0, len(run), 3):
                i = run[a]
                if gr[i]:
                    q = px((G[i] + RXZ[i] * sg * (HW[i] + 2.5))[None])[0]
                    dr.ellipse([q[0] - 1.5, q[1] - 1.5, q[0] + 1.5, q[1] + 1.5], fill=(255, 220, 0, 220))
        if flaechen and not nur_rand:   # neue Auslaufflächen: [(Seite, innen, außen, Farbe)] – Abstände ab Mittellinie je Index
            for sg, I0, I1, colr in flaechen:
                for a in range(0, len(run) - 1):
                    i, j = run[a], run[a + 1]
                    if I1[i] <= I0[i] + 0.3 or I1[j] <= I0[j] + 0.3:
                        continue
                    poly = px(np.array([G[i] + RXZ[i] * sg * I0[i], G[j] + RXZ[j] * sg * I0[j], G[j] + RXZ[j] * sg * I1[j], G[i] + RXZ[i] * sg * I1[i]]))
                    dr.polygon(poly, fill=colr)
        if new is not None and not nur_rand:
            for W, sg in ((new[0], -1), (new[1], 1)):
                dr.line(px(G[run] + RXZ[run] * (sg * W[run])[:, None]), fill=(40, 255, 80, 230), width=2)
    try:
        font = ImageFont.load_default(size=14)
    except Exception:
        font = ImageFont.load_default()
    step = int((marken or (100 if s0 is not None else 250)) / DS)
    for i in idx[::max(1, step)]:
        q = px((G[i] + RXZ[i] * 0)[None])[0]
        dr.text((q[0] + 4, q[1] - 4), str(int(round(i * DS))), fill=(255, 255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0, 255))
        if marken:
            for sg, t in ((-1, 'L'), (1, 'R')):
                p2 = px((G[i] + RXZ[i] * sg * (HW[i] + 14))[None])[0]
                dr.text((p2[0] - 4, p2[1] - 7), t, fill=(255, 255, 80, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if f:
        img.save(f, quality=85)
    return img


if __name__ == '__main__':
    a = sys.argv
    dirg, k = a[1], a[2]
    opt = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    z = int(opt('--z', 17)); out = opt('--aus', '.')
    os.makedirs(out, exist_ok=True)
    E = json.load(open(os.path.join(dirg, k + '.json')))
    s0, s1 = opt('--von'), opt('--bis')
    s0 = float(s0) if s0 else None; s1 = float(s1) if s1 else None
    new = None
    if opt('--edge'):
        d = json.load(open(opt('--edge'))); new = (np.array(d['WL']), np.array(d['WR']))
    f = os.path.join(out, f'{k}_z{z}' + (f'_{int(s0)}_{int(s1)}' if s0 is not None else '') + '.jpg')
    overlay(E, k, z, s0, s1, new, f)
    print(f)
