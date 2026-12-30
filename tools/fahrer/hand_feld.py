#!/usr/bin/env python3
"""Handschuhhand als weiches Abstandsfeld (Mittelhand, vier Finger mit drei Gliedern, Daumen, Stulpe), dann vernetzt und ausgedünnt.
Aufruf:  python3 tools/fahrer/hand_feld.py            -> setzt die Hände in f1fahrer.bin ein (alte Handschuhpunkte entfallen)
Rahmen der Hand: Ursprung Faustmitte, y Griffachse, z zum Fahrer, x nach außen; Meter. Notizen: docs/HAENDE.md
Braucht: numpy, scikit-image, fast_simplification."""
import json, struct, sys, os, numpy as np
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
import fast_simplification as fs
R = lambda a: np.radians(a)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def arc(r, ph, y): return np.array([r * np.cos(R(ph)), y, r * np.sin(R(ph))])
def weiter(r0, ph, r1, l):   # Winkel nach einer Sehne der Länge l von Radius r0 zu r1 (von der Fahrerseite weg)
    return ph - np.degrees(np.arccos(np.clip((r0 * r0 + r1 * r1 - l * l) / (2 * r0 * r1), -1, 1)))
class Hand:
    def __init__(s, rg, W, ax, daumen='hoch', bogen=0):   # bogen: Radius des runden Kranzes, 0 = gerader Griff
        s.bogen = bogen
        s.rg, s.W, s.ax = rg, np.array(W), np.array(ax) / np.linalg.norm(ax); G = s.G = []   # Glieder: Punkte, Radien, Finger, Länge
        fy = [.0350, .0122, -.0105, -.0312]; fr = [.0106, .0110, .0104, .0092]; L = [(.041, .025, .021), (.045, .029, .022), (.041, .027, .022), (.033, .021, .020)]
        ph0 = [16, 12, 6, -2]; s.MCP = []
        for i in range(4):
            r = fr[i]; R0 = rg + r + .0095 - (.002 if i == 3 else 0); y = fy[i]; P = [arc(R0, ph0[i], y)]; ph = ph0[i]; ro = R0
            for j, l in enumerate(L[i]):
                rn = rg + r * (1.0, .96, .90)[j] + .0005; ph = weiter(ro, ph, rn, l); y -= .0012 * (i - 1) * .3 - (.0008 if i == 3 else 0); P.append(arc(rn, ph, y)); ro = rn
            if bogen:   # runder Kranz: Finger gehen vorn um den Kranz und liegen dann flach HINTER Speichen und Stegen, sie greifen nicht durch sie hindurch
                a = rg + r + .0008; z2, z3 = -max(a * .86, .0060 + r), -(.0060 + r * .90); P[1] = np.array([.0015, P[1][1], -a - .0003]); l1, l2 = L[i][1], L[i][2] * .92
                P[2] = np.array([P[1][0] - np.sqrt(l1 * l1 - (P[1][2] - z2) ** 2), P[2][1], z2]); P[3] = np.array([P[2][0] - np.sqrt(l2 * l2 - (z3 - z2) ** 2), P[3][1], z3])
            s.MCP.append(P[0]); G.append(dict(P=P, r=[r * 1.10, r * 1.04, r * .97, r * .86], art='f', i=i))
        side = np.cross(s.ax, [1, 0, 0]); side /= np.linalg.norm(side); up = side if side[1] > 0 else -side
        s.M = [(s.W - s.ax * .004 + up * (.013 - .0088 * i), s.MCP[i], .0145, fr[i] * 1.22) for i in range(4)]
        # Daumen: Grundgelenk am Ballen, liegt schräg nach oben auf der Fahrerseite des Griffs
        t0 = s.W + np.array([-.012, .012, .000]); q = rg + .0115
        if daumen == 'hoch': T = [t0, arc(q + .007, 66, .006), arc(q + .0015, 92, .032), arc(q - .001, 108, .055)]
        else: T = [t0, arc(q + .008, 64, .010), arc(q + .002, 98, .026), arc(q + .000, 128, .034)]
        s.gerade = daumen == 'hoch'; s.T = T; s.Tr = [.0165, .0140, .0118, .0098]
    def feld(s, p, fein=True):
        """Abstand, dazu Längs-/Querlage und Lage der Nähte"""
        if s.bogen:   # Kranzbogen: Griffbereich der Hand mitbiegen, Handgelenk bleibt
            k = np.clip((np.hypot(p[:, 0], p[:, 2]) - .032) / .026, 0, 1); k = 1 - k * k * (3 - 2 * k); p = p.copy(); p[:, 0] += k * np.clip(np.abs(p[:, 1]), 0, .05) ** 2 / (2 * s.bogen)
        n = len(p); ws = np.zeros(n); sl = np.zeros(n); sq = np.zeros(n)
        def kap(a, b, ra, rb, wulst=0):
            ba = b - a; h = np.clip(((p - a) @ ba) / (ba @ ba), 0, 1); d = np.linalg.norm(p - a - h[:, None] * ba, axis=1)
            return d - (ra + (rb - ra) * h - wulst * np.sin(np.pi * h)), h
        def lage(d, l, q): nonlocal ws, sl, sq; w = np.exp(-np.maximum(d, -.004) / .0018); ws += w; sl += w * l; sq += w * q
        ha = None
        for i, (a, b, ra, rb) in enumerate(s.M):
            d, h = kap(a, b, ra, rb, .0005); lage(d, h, i); ha = d if ha is None else smin(ha, d, .0085)
        d, h = kap(s.W + np.array([-.010, -.012, 0]), s.MCP[3] + np.array([-.012, -.004, .012]), .0135, .0125); ha = smin(ha, d, .010)   # Kleinfingerballen
        d, h = kap(s.W + np.array([-.010, .004, 0]), arc(s.rg + .012, 50, .012), .0140, .0120); ha = smin(ha, d, .010)   # Handfläche
        fi = None
        for g in s.G:
            e = None
            for j in range(3):
                d, h = kap(g['P'][j], g['P'][j + 1], g['r'][j], g['r'][j + 1], (.0009, .0010, .0002)[j]); lage(d, 1 + j + h, g['i'])
                e = d if e is None else smin(e, d, .0035)
            fi = e if fi is None else smin(fi, e, .0016)
        da = None
        for j in range(3):
            d, h = kap(s.T[j], s.T[j + 1], s.Tr[j], s.Tr[j + 1], (0, .0008, .0004)[j]); lage(d, .45 + .8 * j + .8 * h, -1.2)
            da = d if da is None else smin(da, d, .005)
        f = smin(ha, fi, .0065); f = smin(f, da, .0085)
        # Stulpe: Rohr entlang des Unterarms, am Ende glatt abgeschnitten
        q = p - s.W; t = q @ s.ax; rr = np.linalg.norm(q - np.outer(t, s.ax), axis=1); k = np.clip(t / .046, 0, 1); rs = .0272 + .0058 * k ** .8 + .0045 * k ** 4 - .55 * np.maximum(-t, 0)
        d = np.maximum(np.maximum(rr - rs, t - .046), -t - .018); f = smin(f, d, .009 * np.clip(1 - (t - .004) / .012, .06, 1))
        f = np.maximum(f, t - .046); sl = sl / np.maximum(ws, 1e-30); sq = sq / np.maximum(ws, 1e-30)
        if True:   # Griff oder Kranz ausgespart: der Handschuh legt sich an, Ballen und Stulpe dringen nicht ein (geprüft mit check_lenkrad.py)
            f = -smin(-f, np.hypot(p[:, 0], p[:, 2]) - s.rg - .0010, .0020)
        if fein:   # Knöchelschutz: glatt aufgesetztes Feld über den Knöcheln, nur außen
            rad = p * [1, 0, 1]; rad /= np.maximum(np.linalg.norm(rad, axis=1), 1e-9)[:, None]; st = lambda a, b, x: (lambda h: h * h * (3 - 2 * h))(np.clip((x - a) / (b - a), 0, 1))
            ab = np.linalg.norm(p * [1, 0, 1], axis=1); f = f - .0015 * st(.58, .66, sl) * (1 - st(1.02, 1.10, sl)) * st(s.rg + .010, s.rg + .014, ab) * st(-.35, .0, sq)
        return f, sl, sq, t
    def netz(s, h=.0013, ziel=9000):
        lo = np.minimum([-.075, -.110, -.075], s.W + s.ax * .046 - .040); hi = np.maximum([.105, .085, .110], s.W + s.ax * .046 + .040); N = np.ceil((hi - lo) / h).astype(int)
        g = np.stack(np.meshgrid(*[lo[k] + h * np.arange(N[k]) for k in range(3)], indexing='ij'), -1).reshape(-1, 3)
        F = np.concatenate([s.feld(g[i:i + 400000])[0] for i in range(0, len(g), 400000)]).reshape(N)
        v, f, _, _ = marching_cubes(F, 0, spacing=(h, h, h)); v = (v + lo).astype(np.float32); f = f.astype(np.int32)
        roh = v[::3].astype(float)
        v, f = fs.simplify(v, f, target_count=ziel, agg=2 if ziel > 3000 else 8); v = v.astype(float)
        n = s.normal(v); v -= n * np.clip(s.feld(v)[0], -.0006, .0006)[:, None]; n = s.normal(v)
        a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; fn = np.cross(b - a, c - a)
        if (fn * n[f[:, 0]]).sum() < 0: f = f[:, ::-1]
        # Verdeckung: Abstand zur Fläche in 4, 8 und 14 mm Höhe
        ao = np.ones(len(v))
        for d, w in ((.003, .3), (.007, .35), (.014, .35)): ao -= w * (1 - np.clip(s.feld(v + n * d, False)[0] / d, 0, 1))
        _, sl, sq, t = s.feld(v); rad = v * [1, 0, 1]; rad /= np.linalg.norm(rad, axis=1)[:, None]; gx = -(n * rad).sum(1)
        # Längs- und Querlage: örtliche Ausgleichsebene über das dichte Rohnetz. Die Rohwerte stehen an den Gelenken still
        # und springen dann, Farbkanten und Nähte zackten dort. Nie von einem Finger zum nächsten mitteln.
        _, l0, q0, _ = s.feld(roh); baum = cKDTree(roh); dd, ii = baum.query(v, k=240, distance_upper_bound=.011); ok = np.isfinite(dd); ii[~ok] = 0; dd[~ok] = 1
        w = np.exp(-(dd / .0048) ** 2) * ok * (np.abs(q0[ii] - sq[:, None]) < .42) * (np.abs(l0[ii] - sl[:, None]) < .9)
        P = np.concatenate([(roh[ii] - v[:, None]) / .005, np.ones((*ii.shape, 1))], 2); A = np.einsum('nk,nki,nkj->nij', w, P, P) + np.diag([.6, .6, .6, 1e-6])
        sl = np.linalg.solve(A, np.einsum('nk,nki,nk->ni', w, P, l0[ii])[..., None])[:, 3, 0]; sq = np.linalg.solve(A, np.einsum('nk,nki,nk->ni', w, P, q0[ii])[..., None])[:, 3, 0]
        # Griffseite ebenso mitteln, sonst zackt die Naht zwischen Rücken und Grifffläche an den Fingerspitzen im Takt der Netzpunkte
        rr = roh * [1, 0, 1]; rr /= np.linalg.norm(rr, axis=1)[:, None]; g0 = -(s.normal(roh) * rr).sum(1); wg = w * np.exp(-(dd / .0060) ** 2)
        gx = (wg * g0[ii]).sum(1) / np.maximum(wg.sum(1), 1e-9)
        # Griffseite über das Netz glätten, sonst verläuft die Naht an den Fingerkuppen gezackt
        import scipy.sparse as sp; e = np.concatenate([f.reshape(-1, 3)[:, [0, 1]], f.reshape(-1, 3)[:, [1, 2]], f.reshape(-1, 3)[:, [2, 0]]]); _, u = np.unique(np.round(v, 5), axis=0, return_inverse=True); u = u.ravel(); e = u[e]
        A = sp.coo_matrix((np.ones(2 * len(e)), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (u.max() + 1,) * 2).tocsr(); A.data[:] = 1; gr = np.maximum(np.asarray(A.sum(1)).ravel(), 1)
        G = np.bincount(u, gx) / np.bincount(u); laenge = np.median(np.linalg.norm(v[f.reshape(-1, 3)[:, 0]] - v[f.reshape(-1, 3)[:, 1]], axis=1)); lauf = int(np.clip((.0035 / laenge) ** 2 * 14, 2, 60))
        for _ in range(lauf): G = .4 * G + .6 * (A @ G) / gr
        gx = np.clip(G[u] * 1.15, -1, 1); print('Naht', round(laenge * 1000, 2), 'mm', lauf)
        assert np.isfinite(sl).all() and np.isfinite(sq).all(); print('Lage', sl.min().round(2), sl.max().round(2), sq.min().round(2), sq.max().round(2))
        m = dict(v=v, n=n, f=f, sl=sl, sq=sq, t=t, gx=gx, ao=np.clip(ao, 0, 1)); w0 = np.arange(41) / 40 * 2 * np.pi
        # Klettband und Endwulst: eigene saubere Ringe um die Stulpe
        e1 = np.cross(s.ax, [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(s.ax, e1); ru = lambda t: .0272 + .0058 * np.clip(t / .046, 0, 1) ** .8 + .0045 * np.clip(t / .046, 0, 1) ** 4
        for prof in ([(.0115, -.0008), (.0118, .0008), (.0126, .0014), (.0254, .0014), (.0262, .0008), (.0265, -.0008)], [(.0400, -.0006), (.0408, .0007), (.0425, .0013), (.0445, .0013), (.0463, .0006), (.0468, -.0012), (.0462, -.0040)]):
            q = np.array([(t, ru(t) + o) for t, o in prof]); dq = np.gradient(q, axis=0); nq = np.stack([-dq[:, 1], dq[:, 0]], 1); nq /= np.linalg.norm(nq, axis=1)[:, None]; k = len(q); b = len(m['v'])
            u = np.cos(w0)[:, None] * e1 + np.sin(w0)[:, None] * e2; V = s.W + q[None, :, :1] * s.ax + q[None, :, 1:] * u[:, None]; NN = nq[None, :, :1] * s.ax + nq[None, :, 1:] * u[:, None]
            F = []
            for i in range(40):
                for j in range(k - 1): a, c = i * k + j, (i + 1) * k + j; F += [(a, c, a + 1), (c, c + 1, a + 1)]
            F = np.array(F); V = V.reshape(-1, 3); NN = NN.reshape(-1, 3); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
            if (fn * NN[F[:, 0]]).sum() < 0: F = F[:, ::-1]
            z = np.zeros(len(V)); add = dict(v=V, n=NN, f=F + b, sl=z, sq=np.repeat(w0 / (2 * np.pi), k), t=np.tile(q[:, 0], 41), gx=z, ao=z + 1)
            for key in m: m[key] = np.concatenate([m[key], add[key]])
        return m
    def normal(s, v, e=.0007):
        n = np.stack([s.feld(v + np.eye(3)[k] * e)[0] - s.feld(v - np.eye(3)[k] * e)[0] for k in range(3)], 1); return n / np.linalg.norm(n, axis=1)[:, None]
def rahmen(c, d, swAx, side):   # Handrahmen in Bindhaltung: x außen, y Griffachse, z zum Fahrer
    y = np.array(d, float); y /= np.linalg.norm(y); z = np.array(swAx, float); z -= y * (z @ y); z /= np.linalg.norm(z); x = np.cross(y, z)
    return np.stack([x if x[0] * (1 if side else -1) > 0 else -x, y, z])
def lesen(datei):
    d = open(datei, 'rb').read(); n = struct.unpack('<I', d[:4])[0]; h = json.loads(d[4:4 + n]); b = 4 + n; N = h['nv']; o = {}
    for k, t, c in FELD: o[k] = np.frombuffer(d, t, N * c, b + h[k]).reshape(N, c).copy()
    o['idx'] = np.frombuffer(d, '<u4' if h.get('i32') else '<u2', h['ni'], b + h['idx']).reshape(-1, 3).astype(int); return h, o
FELD = [('pos', '<f4', 3), ('nrm', '<f4', 3), ('uv', '<f4', 2), ('ry', '<f4', 1), ('rest', '<f4', 3), ('reg', 'u1', 1), ('rn', 'i1', 3), ('bi', 'u1', 4), ('bw', 'u1', 4)]
def schreiben(datei, h, o):
    h = dict(h); N = len(o['pos']); h['nv'] = N; h['ni'] = int(o['idx'].size); B = b''
    for k, t, c in FELD:
        B += b'\0' * (-len(B) % 4); h[k] = len(B); B += o[k].astype(t).tobytes()
    B += b'\0' * (-len(B) % 4); h['idx'] = len(B); gross = N > 65535; B += o['idx'].astype('<u4' if gross else '<u2').tobytes()
    if gross: h['i32'] = 1
    else: h.pop('i32', None)
    j = json.dumps(h, separators=(',', ':')).encode(); j += b' ' * (-(len(j) + 4) % 4); j += b' ' * 0
    open(datei, 'wb').write(struct.pack('<I', len(j)) + j + B)
def einsetzen(datei, rg, c, d, ziel=9000, daumen='hoch', reg=3, bogen=0):   # reg 3: Hand für F1- und F2-Griffe, 4: enge Hand für runde Kränze (Klassiker)
    h, o = lesen(datei); weg = o['reg'][:, 0] == reg; neu = np.cumsum(~weg) - 1; ix = o['idx']; ix = ix[~weg[ix].any(1)]
    for k in o:
        if k != 'idx': o[k] = o[k][~weg]
    o['idx'] = neu[ix]; m = None
    for side in (0, 1):
        sp = np.array([-1 if side else 1, 1, 1.]); M = rahmen(c * sp, d * sp, h['swAx'], side)
        if m is None:
            S, E, W = [np.array(v) for v in h['arm']]; H = Hand(rg, M @ (W - c), M @ (E - W), daumen, bogen); m = H.netz(h=.0013 if ziel > 3000 else .0038, ziel=ziel)
        v = m['v'] @ M + c * sp; n = m['n'] @ M; f = m['f'] if np.linalg.det(M) > 0 else m['f'][:, ::-1]; N = len(v); b = len(o['pos'])
        x = np.clip((m['t'] + .01) / .09, 0, 1); x = x * x * (3 - 2 * x); u = np.round(255 * x); bw = np.stack([255 - u, u, 0 * u, 0 * u], 1); bi = np.tile([[3, 2, 0, 0], [6, 5, 0, 0]][side], (N, 1))
        a = dict(pos=v, nrm=n, uv=np.stack([m['sl'], m['sq']], 1), reg=np.full((N, 1), reg), ry=m['t'][:, None], rest=np.stack([m['gx'], m['t'], 1 + .9 * (1 - m['ao'])], 1), rn=np.round(m['n'] * 127), bi=bi, bw=bw)
        for k in a: o[k] = np.concatenate([o[k], a[k].astype(o[k].dtype)])
        o['idx'] = np.concatenate([o['idx'], f + b])
    schreiben(datei, h, o); print(datei, 'Eckpunkte', len(o['pos']), 'Dreiecke', len(o['idx']), 'je Hand', len(m['v']))
if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    C, D = np.array([-.1512, .6016, .6328]), np.array([-.1375, .9848, .1066])
    einsetzen('f1fahrer.bin', .0215, C, D); einsetzen('f1fahrer.bin', .0148, C, D, daumen='um', reg=4, bogen=.15)
    # Kart: Kranz 19 cm, Rohr 1,92 cm; Griff 15 Grad über der Mitte. Region 3 grob (alle 22 Karts teilen das Netz), Region 4 fein nur für den eigenen Kart (geoNah)
    w = np.radians(15); U = np.array([0, .77875, .62733]); SW = np.array([0, .6228, -.0284])
    C, D = SW + np.array([-.19 * np.cos(w), 0, 0]) + .19 * np.sin(w) * U, np.array([np.sin(w), 0, 0]) + np.cos(w) * U
    einsetzen('kartfahrer.bin', .0192, C, D, ziel=1700, daumen='um', bogen=.19); einsetzen('kartfahrer.bin', .0192, C, D, daumen='um', reg=4, bogen=.19)
    # Roadster (MX-5): eine rechte Hand im eigenen Rahmen, im Spiel für links gespiegelt (makeArms)
    m = Hand(.023, [.034, -.068, .058], [.048, -.19, .324], 'um', .185).netz(); g16 = lambda a, k: np.round(np.clip(a / k, -1, 1) * 32767).astype('<i2')
    P = np.column_stack([g16(m['v'], .16), g16(m['ao'], 1)]); L = np.column_stack([g16(m['sl'], 8), g16(m['sq'], 8), g16(m['t'], .1), g16(m['gx'], 4)]); N = np.zeros((len(P), 4), 'i1'); N[:, :3] = np.round(m['n'] * 127)
    open('hand_rund.bin', 'wb').write(struct.pack('<II', len(P), m['f'].size) + P.tobytes() + L.tobytes() + N.tobytes() + m['f'].astype('<u2').tobytes()); print('hand_rund.bin', len(P), len(m['f']), np.abs(m['v']).max())
