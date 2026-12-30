#!/usr/bin/env python3
"""Misst, wie tief Teile in den Händen stecken (Ausgabe von hand_klipp.js).  python3 hand_klipp.py daten.json
Je Bauteil: abgetastete Punkte im Inneren der Hand, größte Tiefe in mm und ihre Lage. Braucht numpy, scipy, numba."""
import json, sys, numpy as np
from numba import njit, prange
from scipy.spatial import cKDTree
@njit(parallel=True, fastmath=True, cache=False)
def _w(P, T):
    o = np.zeros(len(P))
    for i in prange(len(P)):
        s = 0.
        for j in range(len(T)):
            ax, ay, az = T[j,0,0]-P[i,0], T[j,0,1]-P[i,1], T[j,0,2]-P[i,2]; bx, by, bz = T[j,1,0]-P[i,0], T[j,1,1]-P[i,1], T[j,1,2]-P[i,2]; cx, cy, cz = T[j,2,0]-P[i,0], T[j,2,1]-P[i,1], T[j,2,2]-P[i,2]
            la, lb, lc = np.sqrt(ax*ax+ay*ay+az*az), np.sqrt(bx*bx+by*by+bz*bz), np.sqrt(cx*cx+cy*cy+cz*cz)
            s += np.arctan2(ax*(by*cz-bz*cy)+ay*(bz*cx-bx*cz)+az*(bx*cy-by*cx), la*lb*lc+(ax*bx+ay*by+az*bz)*lc+(bx*cx+by*cy+bz*cz)*la+(cx*ax+cy*ay+cz*az)*lb)
        o[i] = s / (2*np.pi)
    return o
def innen(P, T): return np.abs(_w(P.astype(np.float64), T.astype(np.float64))) > .5   # Windungszahl, robust auch bei offenen Ringen
def punkte(T, h=.0025):
    n = np.minimum(np.ceil(np.sqrt(np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1)) / h).astype(int), 60); r = np.random.default_rng(1); i = np.repeat(np.arange(len(T)), n * n + 1); u = r.random((len(i), 2)); s = u.sum(1) > 1; u[s] = 1 - u[s]
    return T[i, 0] + u[:, :1] * (T[i, 1] - T[i, 0]) + u[:, 1:] * (T[i, 2] - T[i, 0])
def messen(R):
    for L in R['L']:
        for s in (0, 1):
            H = np.array(L['H'][s]).reshape(-1, 3, 3)
            if not len(H): print('keine Hand', s); continue
            S = punkte(H, .001); B = cKDTree(S); lo, hi = S.min(0), S.max(0)
            for m in L['M']:
                P = punkte(np.array(m['T']).reshape(-1, 3, 3)); P = P[((P > lo) & (P < hi)).all(1)]
                if not len(P): continue
                if len(P) > 8000: P = P[:: len(P) // 8000 + 1]
                d, _ = B.query(P); k = np.zeros(len(P), bool); nah = (d < .05) & (d > .0008); k[nah] = innen(P[nah], H.astype(np.float32)); t = d * k * 1000
                if t.max(initial=0) > .8: j = t.argmax(); print(R['d'], L['st'], 'RL'[s] if 0 else s, (m['n'] or m['mat'] or m['par'] or str(m['id']))[:26].ljust(26), f"Punkte {int((t > .8).sum()):5d}  tief {t.max():5.1f} mm", P[j].round(3))
if __name__ == '__main__': messen(json.JSONDecoder().raw_decode(open(sys.argv[1]).read())[0])
