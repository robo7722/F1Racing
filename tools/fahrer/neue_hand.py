"""Neue Hände für f1fahrer.bin (22./23.12.2026): anatomische Faust um den echten Lenkradgriff statt der verbogenen Vorlage.
Form = weich verschmolzene Kapseln (Mittelhand, vier Finger mit je drei Gliedern, Daumen mit Ballen) als Abstandsfunktion, der Griff (GRIP_R) wird ausgespart,
Netz per Surface Nets, Normalen aus dem Gradienten. Rahmen wie f1_hand_nachbearbeitung.py: t entlang der Griffachse, x innen (+) / außen (−), y zum Fahrer (+).
Die alte Hand entfällt bis kurz hinter das Handgelenk, die Stulpe bleibt. Aufruf: python tools/fahrer/neue_hand.py [quelle] [ziel] [--vorschau bild.png]"""
import sys, os, json, struct, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import f1_hand_nachbearbeitung as H
D2 = H.D2; E1 = np.array([-1., 0, 0]); E1 -= D2 * (E1 @ D2); E1 = H.nrm(E1); E2 = np.cross(D2, E1); BAS = np.stack([D2, E1, E2])   # Zeilen: t, x, y
loc = lambda P: (H.to_game(P) - H.CC) @ BAS.T
glob = lambda q: H.from_game(q @ BAS + H.CC)
pol = lambda t, w, r: np.array([t, r * np.cos(np.radians(w)), r * np.sin(np.radians(w))])   # Winkel: 0 innen, 90 Fahrer, 180 außen, 270 vorn
RG = H.GRIP_R + .0012

def kegel(p, a, b, ra, rb):                                             # Kapsel mit zwei Radien
    ab = b - a; h = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(p - a - h[:, None] * ab, axis=1) - (ra + (rb - ra) * h)
def smin(a, b, k): h = np.clip(k - np.abs(a - b), 0, None) / k; return np.minimum(a, b) - h * h * h * k / 6
def smax(a, b, k): return -smin(-a, -b, k)

def form(WR, FA):
    """WR: Handgelenk, FA: Richtung zum Ellbogen (beide im Griffrahmen)."""
    w = np.array([1., 0, 0]); w -= FA * (w @ FA); w = H.nrm(w)           # Handbreite: Zeigefingerseite oben
    # Finger: t, Längenfaktor, Dicke
    # (s, w3, r3): Fingerspitze. Der Zeigefinger greift durch den Schlitz um den Griff; Mittel-, Ring- und kleiner Finger liegen flach hinter dem Quersteg
    # des Foto-Lenkrads (vorher steckten sie 1,5 cm tief darin). Winkel im Handrahmen, im Spiel dreht F1_FIST.r die Hand um 26 Grad zum Fahrer.
    FI = [(.0490, .97, .0124, None), (.0245, 1.04, .0127, (345, .0570)), (.0000, 1.0, .0122, (345, .0560)), (-.0225, .86, .0108, (338, .0520))]
    def f(p):
        d = None
        for i, (t, l, r, sp) in enumerate(FI):
            k0 = pol(t - .002, 196, .0580); k1 = pol(t, 196 + 66 * l, .0495 - (.0127 - r)); k2 = pol(t + .001, 196 + 121 * l, .0432 - (.0127 - r)); k3 = pol(t + .002, 196 + 166 * l, .0398 - (.0127 - r))
            if sp: k2 = pol(t + .001, 312 if i < 3 else 300, .0440); k3 = pol(t + .002, *sp)
            m0 = WR + w * (.0195 - .013 * i) + FA * .002
            mh = kegel(p, m0, k0, .0190, r + .0036)                       # Mittelhandknochen mit Handrücken
            fi = smin(kegel(p, k0, k1, r + .0022, r + .0006), kegel(p, k1, k2, r + .0008, r - .0002), .010); fi = smin(fi, kegel(p, k2, k3, r + .0001, r - .0014), .008)
            kn = np.linalg.norm((p - k0 - pol(0, 210, .003)), axis=1) - (r + .0022); fi = smin(fi, kn, .014)     # Knöchel
            d = ((mh, fi),) if d is None else d + ((mh, fi),)
        ruck, fing = d[0]
        for q in d[1:]: ruck = smin(ruck, q[0], .020); fing = smin(fing, q[1], .0075)   # Handrücken eine Fläche, zwischen den Fingern bleibt eine weiche Rille
        g = smin(ruck, fing, .014)
        hand = smin(kegel(p, pol(.040, 164, .0452), pol(-.020, 148, .0470), .0175, .0180), kegel(p, WR - FA * .012 - w * .012, pol(-.024, 166, .0455), .0205, .0155), .014)   # Handfläche, Kleinfingerballen
        g = smin(g, hand, .012)
        # Daumen: Sattelgelenk, Ballen, Grund- und Endglied, Kuppe leicht abgeflacht
        c0 = WR + w * .016 + np.array([0, .018, -.006]); c1 = pol(.0270, 118, .0505); c2 = pol(.0430, 77, .0432); c3 = pol(.0520, 45, .0410)
        b = smin(kegel(p, c0, c1, .0185, .0160), np.linalg.norm((p - (c0 * .45 + c1 * .55)) / np.array([1.25, 1, 1]), axis=1) - .0195, .010)
        th = smin(kegel(p, c1, c2, .0150, .0134), np.linalg.norm(p - c1, axis=1) - .0156, .012); th = smin(th, kegel(p, c2, c3, .0140, .0122), .008)
        netzh = kegel(p, pol(.030, 134, .0500), pol(.046, 172, .0520), .0125, .0120)   # Haut zwischen Daumen und Zeigefinger
        g = smin(g, netzh, .016); g = smin(g, smin(b, th, .012), .016)
        g = smin(g, kegel(p, WR + FA * .000, WR + FA * .034, .0275, .0385), .022)   # Handgelenk weitet sich in die Stulpe
        return smax(g, RG - np.hypot(p[:, 1], p[:, 2]), .003)             # Griff ausgespart
    return f

def netz(f, lo, hi, h):
    n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)
    V = np.concatenate([f(G[i:i + 200000]) for i in range(0, len(G), 200000)]).reshape(n); I = V < 0
    c = np.zeros(tuple(n - 1) + (3,)); z = np.zeros(tuple(n - 1))
    ec = [(np.array(o), a) for a in range(3) for o in [[(0, u, v), (u, 0, v), (u, v, 0)][a] for u in (0, 1) for v in (0, 1)]]
    for o, a in ec:                                                       # Schnittpunkte je Zellkante mitteln
        s0 = tuple(slice(o[k], n[k] - 1 + o[k]) for k in range(3)); o1 = o.copy(); o1[a] += 1; s1 = tuple(slice(o1[k], n[k] - 1 + o1[k]) for k in range(3))
        A, B = V[s0], V[s1]; m = (A < 0) != (B < 0); t = np.where(m, A / np.where(m, A - B, 1), 0); q = np.broadcast_to(o.astype(float), c.shape).copy(); q[..., a] += t; c += q * m[..., None]; z += m
    act = z > 0; idx = -np.ones(act.shape, int); idx[act] = np.arange(act.sum()); ij = np.argwhere(act); P = lo + h * (ij + c[act] / z[act][:, None]); F = []
    for a in range(3):
        b, d = (a + 1) % 3, (a + 2) % 3; s = [slice(1, n[k] - 1) for k in range(3)]; s[a] = slice(0, n[a] - 1); s1 = list(s); s1[a] = slice(1, n[a]); A, B = I[tuple(s)], I[tuple(s1)]
        q = np.argwhere(A != B); off = np.array([1, 1, 1]); off[a] = 0; q = q + off; e = np.eye(3, dtype=int)
        v = [idx[tuple((q - u * e[b] - w * e[d]).T)] for u, w in ((0, 0), (1, 0), (1, 1), (0, 1))]; rein = I[tuple(q.T)]
        Q = np.stack(v, 1); Q[~rein] = Q[~rein][:, ::-1]; F += [Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]
    F = np.vstack(F)
    for _ in range(3): d = f(P); g = grad(f, P); P = P - g * np.clip(d, -h, h)[:, None] * .8
    N = grad(f, P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    if (fn * N[F].mean(1)).sum() < 0: F = F[:, ::-1]
    return P, F, N
def grad(f, P, e=4e-4):
    g = np.stack([f(P + e * np.eye(3)[k]) - f(P - e * np.eye(3)[k]) for k in range(3)], 1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-12)

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; vor = sys.argv[sys.argv.index('--vorschau') + 1] if '--vorschau' in sys.argv else None
    if vor: a = [x for x in a if x != vor]
    src = a[0] if a else 'f1fahrer.bin'; dst = a[1] if len(a) > 1 else src; B, h, b = H.read(src); nv = h['nv']
    if h.get('hand2'): print('schon neu gebaut (hand2) – Ursprungsdatei verwenden'); return
    A = lambda k, d, n: H.arr(B, h, b, k, d, nv * n).reshape(-1, n) if n > 1 else H.arr(B, h, b, k, d, nv)
    D = dict(pos=A('pos', np.float32, 3).astype(float), nrm=A('nrm', np.float32, 3), uv=A('uv', np.float32, 2), reg=A('reg', np.uint8, 1), ry=A('ry', np.float32, 1), rest=A('rest', np.float32, 3), rn=A('rn', np.int8, 3), bi=A('bi', np.uint8, 4), bw=A('bw', np.uint8, 4))
    F = np.frombuffer(B, np.uint32 if h.get('i32') else np.uint16, h['ni'], b + h['idx']).reshape(-1, 3).astype(int); M = np.diag([-1., 1, 1]); sh, el, wr = [np.array(x) for x in h['arm']]
    W = loc(np.array([wr, el])); WR, FA = W[0], H.nrm(W[1] - W[0]); f = form(WR, FA); P, T, N = netz(f, np.array([-.115, -.125, -.085]), np.array([.085, .075, .160]), .0047)
    k = (P - WR) @ FA < .031; keep = k[T].all(1); T = T[keep]; u = np.unique(T); m = -np.ones(len(P), int); m[u] = np.arange(len(u)); P, N, T = P[u], N[u], m[T]
    print('neue Hand: Punkte', len(P), 'Dreiecke', len(T), 'kleinster Griffabstand', round((np.hypot(P[:, 1], P[:, 2]).min() - H.GRIP_R) * 780, 2), 'mm')
    gl = D['reg'] == 3; weg = gl & (D['rest'][:, 1] < .020); F = F[~weg[F].any(1)]; neu = {k_: [v] for k_, v in D.items()}; FF = [F]; n0 = nv
    for sx in (1, -1):
        G = glob(P); Ng = (N @ BAS) @ H.Q @ H.R_W.T; S = T
        if sx < 0: G, Ng, S = G @ M, Ng @ M, T[:, ::-1]
        gm = np.where(gl & (D['pos'][:, 0] * sx < 0))[0]; j = gm[cKDTree(D['pos'][gm]).query(G)[1]]; cw = ((G if sx > 0 else G @ M) - wr) @ H.nrm(el - wr)
        rd = P * [0, 1, 1]; rl = np.linalg.norm(rd, axis=1, keepdims=True); pad = np.clip(-(N * rd / rl).sum(1), 0, 1) * (rl[:, 0] < .062); hb = int(np.bincount(D['bi'][gm, D['bw'][gm].argmax(1)]).argmax())
        bi = D['bi'][j].copy(); bw = D['bw'][j].copy(); st = cw < .004; bi[st] = [hb, 0, 0, 0]; bw[st] = [255, 0, 0, 0]
        for key, v in dict(pos=G, nrm=Ng, uv=np.c_[.75 + .4 * P[:, 0], .5 + .4 * P[:, 2]], reg=np.full(len(P), 3, np.uint8), ry=np.full(len(P), -1., np.float32), rest=np.c_[pad, cw, np.ones(len(P))], rn=np.zeros((len(P), 3), np.int8), bi=bi, bw=bw).items(): neu[key].append(v)
        FF.append(S + n0); n0 += len(P)
    D = {k_: np.concatenate(v) for k_, v in neu.items()}; F = np.vstack(FF); u = np.unique(F); m = -np.ones(len(D['pos']), int); m[u] = np.arange(len(u)); F = m[F]; D = {k_: v[u] for k_, v in D.items()}
    if vor: bild(P, T, N, vor)
    if '--nur-bild' in sys.argv: return
    h2 = dict(h); h2.update(hand2='v3.10', nv=int(len(u)), ni=int(F.size)); i32 = len(u) > 65535; h2['i32'] = i32; data = bytearray(); ty = dict(pos=np.float32, nrm=np.float32, uv=np.float32, reg=np.uint8, ry=np.float32, rest=np.float32, rn=np.int8, bi=np.uint8, bw=np.uint8)
    for key, v in [(q, D[q].astype(ty[q])) for q in ty] + [('idx', F.astype(np.uint32 if i32 else np.uint16))]:
        while len(data) % 4: data.append(0)
        h2[key] = len(data); data += np.ascontiguousarray(v).tobytes()
    hj = json.dumps(h2, separators=(',', ':')).encode()
    while (4 + len(hj)) % 4: hj += b' '
    open(dst, 'wb').write(struct.pack('<I', len(hj)) + hj + bytes(data)); print('geschrieben', dst, 'Punkte', nv, '->', len(u))

def bild(P, T, N, ziel):
    """Kontrollbild aus vier Richtungen (Tiefenpuffer, einfache Beleuchtung), Griff als dunkler Zylinder"""
    from PIL import Image
    a = np.linspace(0, 2 * np.pi, 40); tt = np.linspace(-.11, .10, 50); C = np.array([[t, H.GRIP_R * np.cos(x), H.GRIP_R * np.sin(x)] for t in tt for x in a]); CN = C * [0, 1, 1] / H.GRIP_R; CT = [(i * 40 + j, i * 40 + (j + 1) % 40, (i + 1) * 40 + j) for i in range(49) for j in range(40)] + [((i + 1) * 40 + j, i * 40 + (j + 1) % 40, (i + 1) * 40 + (j + 1) % 40) for i in range(49) for j in range(40)]
    Q = np.vstack([P, C]); NN = np.vstack([N, CN]); TT = np.vstack([T, np.array(CT) + len(P)]); farb = np.r_[np.ones(len(P)), np.full(len(C), .22)]; S = 640; out = Image.new('RGB', (S * 4, S))
    for k, (blick, oben) in enumerate((((0, 0, 1), (1, 0, 0)), ((0, -1, .15), (1, 0, 0)), ((0, .2, -1), (1, 0, 0)), ((.45, .35, 1), (1, 0, 0)))):   # Fahrer, außen, vorn, schräg oben innen
        v = H.nrm(np.array(blick, float)); r = H.nrm(np.cross(oben, v)); o = np.cross(v, r); X = (Q @ r) / .26 * S + S / 2; Y = S / 2 - (Q @ o) / .26 * S - 20; Z = Q @ v; L = np.clip(NN @ H.nrm(v + .5 * o + .35 * r), 0, 1) * .8 + .15; zb = np.full((S, S), -9.); im = np.zeros((S, S))
        for a_, b_, c_ in TT:
            x = X[[a_, b_, c_]]; y = Y[[a_, b_, c_]]; x0, x1, y0, y1 = int(max(0, x.min())), int(min(S - 1, x.max()) + 1), int(max(0, y.min())), int(min(S - 1, y.max()) + 1); de = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if x1 <= x0 or y1 <= y0 or abs(de) < 1e-9: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1).clip(0, S - 1), np.arange(y0, y1 + 1).clip(0, S - 1)); u = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / de; w = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / de; m = (u >= -.01) & (w >= -.01) & (u + w <= 1.01); z = u * Z[a_] + w * Z[b_] + (1 - u - w) * Z[c_]; s = (u * L[a_] + w * L[b_] + (1 - u - w) * L[c_]) * farb[a_]; m &= z > zb[gy, gx]; zb[gy[m], gx[m]] = z[m]; im[gy[m], gx[m]] = s[m]
        out.paste(Image.fromarray((im * 255).clip(0, 255).astype('uint8')).convert('RGB'), (k * S, 0))
    out.save(ziel); print('Bild', ziel)

if __name__ == '__main__': main()
