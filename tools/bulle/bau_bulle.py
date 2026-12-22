# Bulle von Spielberg: weiche Grundform (Abstandsfeld aus Ellipsoiden und Kapseln, nach Foto ausgemessen) -> feines Netz -> grobe Facetten (Voronoi auf der Oberfläche)
# -> jede Facette in unregelmäßige Teilstücke mit ausgeschnittenen Löchern (Durchbrüche der Stahlhaut). Ausgabe: bulle.bin (uint32 Zahl der Punkte, int16 x,y,z in Millimetern/2)
# Aufruf: python tools/bulle/bau_bulle.py [bulle.bin]     Achsen: x nach vorn, y nach oben, z zur Seite, Meter
import numpy as np, heapq, struct, sys
rng = np.random.default_rng(7)
def ell(P, c, r):
    q = (P - c) / r; k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / r, axis=-1); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def kap(P, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def feld(P):
    A = lambda *v: np.array(v, float)
    d = ell(P, A(-4.7, 8.3, 0), A(2.5, 2.05, 1.95)); d = smin(d, ell(P, A(-1.6, 8.5, 0), A(3.3, 1.95, 1.75)), .9); d = smin(d, ell(P, A(2.2, 9.9, 0), A(3.2, 2.7, 2.0)), .9)
    d = smin(d, ell(P, A(3.4, 7.7, 0), A(2.3, 2.4, 1.85)), .8); d = smin(d, ell(P, A(5.4, 9.1, 0), A(2.0, 1.95, 1.45)), .8)
    d = smin(d, kap(P, (7.35, 8.75, 0), (6.15, 6.35, 0), 1.2, .72), .45); d = smin(d, ell(P, A(5.95, 6.15, 0), A(.8, .62, .72)), .25)   # Kopf, Maul
    d = smin(d, kap(P, (5.0, 7.4, 0), (3.6, 5.9, 0), .55, .5), .5)   # Wamme
    S = P * np.array([1, 1, 1.]); S[..., 2] = np.abs(S[..., 2])
    d = smin(d, kap(S, (7.0, 9.1, 1.0), (6.5, 8.75, 2.05), .34, .16), .15)   # Ohren
    d = smin(d, kap(S, (3.3, 7.0, 1.35), (4.1, 5.3, 1.45), .95, .55), .5); d = smin(d, kap(S, (4.1, 5.3, 1.45), (2.1, 4.75, 1.4), .5, .34), .2); d = smin(d, kap(S, (2.1, 4.75, 1.4), (1.2, 5.1, 1.4), .38, .42), .15)   # Vorderbeine angezogen
    for z, st, sp, hu in ((1.35, (-3.3, 5.4), (-4.7, 2.75), (-4.0, .25)), (-1.35, (-5.5, 5.4), (-7.3, 3.3), (-8.5, .25))):
        d = smin(d, kap(P, (-4.7, 7.9, z * .85), (st[0], st[1], z * 1.1), 1.65, 1.05), .6); d = smin(d, kap(P, (st[0], st[1], z * 1.1), (sp[0], sp[1], z), .95, .48), .35)
        d = smin(d, kap(P, (sp[0], sp[1], z), (hu[0], hu[1] + .5, z), .46, .36), .2); d = smin(d, ell(P, A(hu[0] + .15, hu[1] + .1, z), A(.62, .42, .5)), .15)
    return d
def netz(h=.2):   # Surface Nets
    lo = np.array([-9.8, -.6, -3.4]); n = np.ceil((np.array([9.4, 13.4, 3.4]) - lo) / h).astype(int); ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]; F = feld(np.stack(np.meshgrid(*ax, indexing='ij'), -1))
    idx = -np.ones(np.array(F.shape) - 1, int); V = []; e = [(a, b) for a in range(8) for b in range(8) if a < b and bin(a ^ b).count('1') == 1]; C = np.array([[k & 1, k >> 1 & 1, k >> 2 & 1] for k in range(8)])
    G = np.stack([F[c[0]:F.shape[0] - 1 + c[0], c[1]:F.shape[1] - 1 + c[1], c[2]:F.shape[2] - 1 + c[2]] for c in C]); akt = (G.min(0) < 0) & (G.max(0) >= 0)
    for i, j, k in np.argwhere(akt):
        g = G[:, i, j, k]; p = [C[a] + (C[b] - C[a]) * g[a] / (g[a] - g[b]) for a, b in e if (g[a] < 0) != (g[b] < 0)]; idx[i, j, k] = len(V); V.append(lo + h * (np.array([i, j, k]) + np.mean(p, 0)))
    T = []
    for a in range(3):
        u, v = (a + 1) % 3, (a + 2) % 3; s0 = [slice(None)] * 3; s1 = list(s0); s0[a] = slice(0, -1); s1[a] = slice(1, None); W = (F[tuple(s0)] < 0) != (F[tuple(s1)] < 0)
        for q in np.argwhere(W):
            if q[u] == 0 or q[v] == 0: continue
            c = []
            for du, dv in ((-1, -1), (0, -1), (0, 0), (-1, 0)):
                w = q.copy(); w[u] += du; w[v] += dv; c.append(idx[tuple(w)] if all(w[m] < idx.shape[m] for m in range(3)) else -1)
            if min(c) < 0: continue
            if F[tuple(q)] >= 0: c = c[::-1]
            T += [(c[0], c[1], c[2]), (c[0], c[2], c[3])]
    return np.array(V), np.array(T)
V, T = netz(); N = [set() for _ in V]
for a, b, c in T: N[a] |= {b, c}; N[b] |= {a, c}; N[c] |= {a, b}
# Saatpunkte: im Rumpf weit, an Kopf und Beinen eng
def weite(p): return .62 if p[0] > 5.4 else .55 if p[1] < 3.6 else .72 if p[1] < 5.6 else 1.1
saat = []
for i in rng.permutation(len(V)):
    if all(np.linalg.norm(V[i] - V[j]) > .5 * (weite(V[i]) + weite(V[j])) for j in saat): saat.append(i)
lab = -np.ones(len(V), int); D = np.full(len(V), 1e9); Q = []
for k, i in enumerate(saat): D[i] = 0; lab[i] = k; Q.append((0., i, k))
heapq.heapify(Q)
while Q:
    d, i, k = heapq.heappop(Q)
    if d > D[i] or lab[i] != k: continue
    for j in N[i]:
        e = d + np.linalg.norm(V[i] - V[j])
        if e < D[j]: D[j] = e; lab[j] = k; heapq.heappush(Q, (e, j, k))
P = V[saat]; gr = {}
for a, b, c in T:
    q = (lab[a], lab[b], lab[c])
    if len(set(q)) == 3: gr.setdefault(tuple(sorted(q)), q)
O = []; rand_ = lambda a, b: a + (b - a) * rng.random()
def loch(A, B, C, gross):   # Dreieck mit unregelmäßigem Loch
    m = (A + B + C) / 3; I = [m + (X - m) * rand_(gross * .75, gross) for X in (A, B, C)]
    for (X, Y), (U, W) in zip(((A, B), (B, C), (C, A)), ((I[0], I[1]), (I[1], I[2]), (I[2], I[0]))): O.extend([X, Y, W, X, W, U])
def teil(A, B, C, tief):
    l = max(np.linalg.norm(A - B), np.linalg.norm(B - C), np.linalg.norm(C - A))
    if l < .85 or tief > 2:
        w = rng.random(); voll = (A[1] + B[1] + C[1]) / 3 < 2.2 or ((A[0] + B[0] + C[0]) / 3 > 6.0)
        if voll or w < .16 or l < .3: O.extend([A, B, C])
        else: loch(A, B, C, rand_(.62, .84))
        return
    L = [np.linalg.norm(A - B), np.linalg.norm(B - C), np.linalg.norm(C - A)]; k = int(np.argmax(L)); A, B, C = ((A, B, C), (B, C, A), (C, A, B))[k]; M = A + (B - A) * rand_(.38, .62); teil(A, M, C, tief + 1); teil(M, B, C, tief + 1)
for q in gr.values(): teil(*[P[i] for i in q], 0)
O = np.array(O, float); out = sys.argv[1] if len(sys.argv) > 1 else 'bulle.bin'
open(out, 'wb').write(struct.pack('<I', len(O)) + np.round(O * 2000).clip(-32767, 32767).astype('<i2').tobytes())
print('Feinnetz', len(V), 'Facetten', len(gr), 'Dreiecke', len(O) // 3, 'Höhe', O[:, 1].max().round(2), 'Länge', np.ptp(O[:, 0]).round(2))
