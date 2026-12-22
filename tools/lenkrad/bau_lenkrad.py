"""Baut den Lenkradkörper als EIN geschlossenes Netz aus dem Umriss der Fotovorlage (textures/lenkrad.jpg): Mittelteil, Ohren, Querstege und Griffe ohne Naht.
Aufruf: python tools/lenkrad/bau_lenkrad.py  ->  lenkrad.bin
Maße: halbe Fotopunkte (Vorlage 2720 breit); Maßstab 5320 Fotopunkte je Meter – damit liegen die Griffe der Vorlage auf der Faustachse der Fahrerhände (F1_FIST).
Format: uint32 nv, ni, ni_carbon | int16 pos*3 (/100000 m) | int8 normal*3 + 1 frei | uint16 uv*2 (/65535, Fotopunkte 2720 x 3072) | uint16 Index (erst Carbon, dann Wildleder)
"""
import numpy as np, struct, os
from scipy.ndimage import distance_transform_edt, gaussian_filter
from scipy.spatial import Delaunay, cKDTree
from matplotlib.path import Path
import contourpy
K = 5320.0
A = [(678.5,24),(600,25),(520,29),(440,34),(380,38.5),(300,45.5),(250,54),(223,63),(204,78),(184,106),(167,133),(154,157),(142,166),(134,190),(118,235),(103,295),(94,350),(92,400),(96,480),(106,560),(120,640),(133,700),(143,727),(160,739),(185,741),(215,733),(243,716),(256,692),(252,650),(238,598),(222,540),(216,497),(219,472),(235,455),(265,448),(307,451),(330,458),(350,465),(361,464),(365,482),(375,520),(400,549),(430,569),(475,586),(560,602),(678.5,609)]
H = [(257,214),(263,200),(277,190),(298,187),(320,191),(345,201),(361,213),(368,232),(370,262),(368,300),(362,322),(335,328),(302,334),(265,336),(242,329),(227,313),(222,293),(229,265),(243,237)]
def glatt(P, zu, n=3):
    P = np.array(P, float)
    for _ in range(n):
        Q = np.roll(P, -1, 0) if zu else P[1:]; B = P if zu else P[:-1]; R = np.empty((2 * len(B), 2)); R[::2] = B * .75 + Q * .25; R[1::2] = B * .25 + Q * .75
        P = R if zu else np.concatenate([P[:1], R, P[-1:]])
    return P
def meter(P): P = np.asarray(P, float); return np.stack([(P[:, 0] * 2 - 1357) / K, .0335 - (P[:, 1] * 2 - 364) / K], 1)
def gleich(P, d, zu=True):
    Q = np.concatenate([P, P[:1]]) if zu else P; L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(4, int(round(L[-1] / d))); t = np.linspace(0, L[-1], n, endpoint=False); return np.stack([np.interp(t, L, Q[:, 0]), np.interp(t, L, Q[:, 1])], 1)
a = meter(glatt(A, False)); a = np.concatenate([a, (a * [-1, 1])[::-1][1:-1]]); hl = meter(glatt(H, True)); ho = [hl, hl * [-1, 1]]
g = .00025; xs = np.arange(-.25, .25, g); ys = np.arange(-.19, .12, g); X, Y = np.meshgrid(xs, ys); pt = np.stack([X.ravel(), Y.ravel()], 1)
inn = lambda q: Path(a).contains_points(q) & ~Path(ho[0]).contains_points(q) & ~Path(ho[1]).contains_points(q)
M = inn(pt).reshape(X.shape); D = distance_transform_edt(M) * g; Ds = gaussian_filter(D, 3)
def bil(F, q):
    fx = (q[:, 0] - xs[0]) / g; fy = (q[:, 1] - ys[0]) / g; i = np.clip(fx.astype(int), 0, len(xs) - 2); j = np.clip(fy.astype(int), 0, len(ys) - 2); u = fx - i; v = fy - j
    return F[j, i] * (1 - u) * (1 - v) + F[j, i + 1] * u * (1 - v) + F[j + 1, i] * (1 - u) * v + F[j + 1, i + 1] * u * v
st = lambda e0, e1, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - e0) / (e1 - e0), 0, 1))
def griff(q): return st(.120, .182, np.abs(q[:, 0]))
def mitte(q): s = griff(q); return .015 + s * (.028 + .12 * (q[:, 1] + .038) - .015)
def halb(q): return .017 + griff(q) * .0075
def rund(q): return .006 + st(.14, .178, np.abs(q[:, 0])) * .0165
def prof(q, d): r = rund(q); t = np.clip(d / r, 0, 1); h = halb(q); k = np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)); return h - np.minimum(r, h - .0005) * (1 - k)
rand = np.concatenate([gleich(a, .003), gleich(ho[0], .0028), gleich(ho[1], .0028)]); nr = len(rand); P = [rand]
C = contourpy.contour_generator(xs, ys, D)
for d, ab in [(.0006, .003), (.0018, .003), (.0036, .0034), (.006, .0042), (.010, .006), (.015, .0075), (.0205, .010)]:
    for l in C.lines(d):
        l = l[:-1] if np.allclose(l[0], l[-1]) else l
        if len(l) < 12: continue
        l = gleich(l, ab)
        if d > .007: l = l[np.abs(l[:, 0]) > .118]
        P.append(l)
gx, gy = np.meshgrid(np.arange(-.12, .1201, .012), np.arange(-.09, .1, .012)); q = np.stack([gx.ravel(), gy.ravel()], 1); q = q[inn(q)]; P.append(q[bil(D, q) > .010])
V = np.concatenate(P); t = cKDTree(V); weg = {j for i, j in t.query_pairs(.0009) if j >= nr}; V = V[[i for i in range(len(V)) if i not in weg]]
T = Delaunay(V).simplices; c = V[T].mean(1); T = T[inn(c)]; e1 = V[T[:, 1]] - V[T[:, 0]]; e2 = V[T[:, 2]] - V[T[:, 0]]; fl = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]; T = T[np.abs(fl) > 1e-9]; fl = fl[np.abs(fl) > 1e-9]; T[fl < 0] = T[fl < 0][:, ::-1]
d = bil(D, V); d[:nr] = 0; n = len(V); zf = mitte(V) + prof(V, d); zb = mitte(V) - prof(V, d)
pos = np.concatenate([np.c_[V, zf], np.c_[V, zb]]); idx = np.concatenate([T, T[:, ::-1] + n])
# Seitenwand zwischen Vorder- und Rückkante
E = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); u, z = np.unique(E, axis=0, return_counts=True); rk = {tuple(e) for e in u[z == 1]}; W = []
for tr in T:
    for i, j in ((0, 1), (1, 2), (2, 0)):
        p, r = tr[i], tr[j]
        if (min(p, r), max(p, r)) in rk: W += [(p, p + n, r), (r, p + n, r + n)]
allT = np.concatenate([idx, np.array(W)]); N = np.zeros_like(pos); f = np.cross(pos[allT[:, 1]] - pos[allT[:, 0]], pos[allT[:, 2]] - pos[allT[:, 0]])
for k in range(3): np.add.at(N, allT[:, k], f)
N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
gy_, gx_ = np.gradient(Ds, g); G = np.stack([bil(gx_, V), bil(gy_, V)], 1); G /= np.maximum(np.linalg.norm(G, axis=1, keepdims=True), 1e-6)
q = V + G * np.clip(.0016 - d, 0, None)[:, None]   # Rand: Bildpunkte minimal nach innen, kein Hintergrund an der Kante
uv = np.concatenate([q, q])
# Wand bekommt eigene Eckpunkte: hinten ist das Bild nach innen gespiegelt (keine Schlieren)
wv = {}; pz, nz, uz = list(pos), list(N), list(uv); W2 = []
for tri in W:
    o = []
    for i in tri:
        if i not in wv: b = i % n; wv[i] = len(pz); pz.append(pos[i]); nz.append(N[i]); uz.append(V[b] + G[b] * (.0016 if i < n else .0016 + max(.002, zf[b] - zb[b])))
        o.append(wv[i])
    W2.append(o)
pos, N, uv = map(np.array, (pz, nz, uz)); idx = np.concatenate([idx, np.array(W2)])
hp = np.stack([(np.abs(uv[:, 0]) * -K + 1357) / 2, (364 - (uv[:, 1] - .0335) * K) / 2], 1); m = hp[idx].mean(1)
leder = (m[:, 0] < 302) & ((m[:, 1] - 157) > (m[:, 0] - 154) * (56 / 103)) ; idx = np.concatenate([idx[~leder], idx[leder]])
U = np.stack([(1357 + uv[:, 0] * K) / 2720, .5 - (364 - (uv[:, 1] - .0335) * K) / 3072], 1)
B = struct.pack('<III', len(pos), idx.size, int((~leder).sum() * 3)) + np.round(pos * 1e5).astype('<i2').tobytes(); B += b'\0' * (-len(B) % 4)
B += np.c_[np.round(N * 127), np.zeros(len(N))].astype('i1').tobytes() + np.round(np.clip(U, 0, 1) * 65535).astype('<u2').tobytes() + idx.astype('<u2').tobytes()
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lenkrad.bin'), 'wb').write(B); print(len(pos), 'Punkte', len(idx), 'Dreiecke', len(B), 'Byte', 'Griffmitte x', round(float(V[(np.abs(V[:, 1] + .02) < .004) & (V[:, 0] > .15)][:, 0].mean()), 4))
