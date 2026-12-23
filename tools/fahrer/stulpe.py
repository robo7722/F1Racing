"""Handschuh-Stulpe neu: entfernt den Rest der alten Hand (Ring mit gezacktem Anfang) und zieht den glatten Rand der neuen Hand
in Ringen Richtung Ellbogen weiter, am Ende nach innen umgeschlagen. Aufruf: python tools/fahrer/stulpe.py [--schreiben]"""
import json, struct, sys, collections
import numpy as np
p = 'f1fahrer.bin'; B = open(p, 'rb').read(); hl = struct.unpack('<I', B[:4])[0]; h = json.loads(B[4:4 + hl]); b = 4 + hl; n = h['nv']
ART = dict(pos=('<f4', 3), nrm=('<f4', 3), uv=('<f4', 2), reg=('u1', 1), ry=('<f4', 1), rest=('<f4', 3), rn=('i1', 3), bi=('u1', 4), bw=('u1', 4))
D = {k: np.frombuffer(B, t, n * c, b + h[k]).reshape(-1, c).copy() for k, (t, c) in ART.items() if k in h}
I = np.frombuffer(B, '<u4' if h['i32'] else '<u2', h['ni'], b + h['idx']).reshape(-1, 3).astype(int)
print({k: v for k, v in h.items() if k not in ART})
P, A, R = D['pos'], D['rest'], D['reg'][:, 0]
key = {}; m = np.array([key.setdefault(tuple(np.round(q, 5)), len(key)) for q in P]); par = list(range(len(key)))
def fd(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
gl = (R[I] == 3).all(1)
for t in m[I[gl]]: par[fd(t[0])] = fd(t[1]); par[fd(t[1])] = fd(t[2])
comp = np.array([fd(m[t[0]]) if g else -1 for t, g in zip(I, gl)]); weg = np.zeros(len(I), bool); neuV = {k: [] for k in D}; neuI = []; nn = n
for c in np.unique(comp[gl]):
    v = np.unique(I[comp == c]); print('Teil', c, len(v), 'cw', A[v, 1].min().round(4), A[v, 1].max().round(4), 'x', P[v, 0].mean().round(3))
    if A[v, 1].min() > 0.01: weg |= comp == c; continue
    E = collections.Counter(); ges = {}
    for t in I[comp == c]:
        for i in range(3): a, d = t[i], t[(i + 1) % 3]; k = tuple(sorted((m[a], m[d]))); E[k] += 1; ges[k] = (a, d)
    nx = {m[ges[k][0]]: (ges[k][0], m[ges[k][1]]) for k, z in E.items() if z == 1 and A[ges[k][0], 1] > 0.012}
    if not nx: continue
    s = next(iter(nx)); L = [nx[s][0]]; q = nx[s][1]
    while q != s and q in nx and len(L) < 999: L.append(nx[q][0]); q = nx[q][1]
    L = np.array(L); print('  Rand', len(nx), 'Schleife', len(L), 'zu', q == s, 'cw', A[L, 1].min().round(4), A[L, 1].max().round(4), 'bi', D['bi'][L[:2]].tolist(), 'bw', D['bw'][L[:2]].tolist())
    # Achse aus dem Verlauf von cw, Ringe: Weg nach hinten, Aufweitung
    v2 = v[A[v, 1] > 0]; ax = np.array([np.linalg.lstsq(np.c_[P[v2] - P[v2].mean(0), np.ones(len(v2))], A[v2, 1], rcond=None)[0][:3]])[0]; ax /= np.linalg.norm(ax)
    r0 = P[L] - P[L].mean(0); r0 -= np.outer(r0 @ ax, ax); ra = np.linalg.norm(r0, axis=1, keepdims=True); rn = r0 / ra; ziel = ra * .5 + ra.mean() * .5; print('  Radius', ra.min().round(4), ra.mean().round(4), ra.max().round(4), 'Achse', ax.round(3))
    cw0 = A[L, 1]; RG = [(0, 0), (.25, .0006), (.5, .0013), (.75, .0022), (.93, .0030), (1, .0026), (1.0, .0004), (.90, -.0006)]; ringe = []; bew = A[L, 1:2]
    for j, (f, auf) in enumerate(RG):
        cw = cw0 + (0.046 - cw0) * f; w = min(f * 1.4, 1); Q = P[L].mean(0) + ax * ((P[L] - P[L].mean(0)) @ ax)[:, None] + ax * (cw - cw0)[:, None] + rn * (ra * (1 - w) + ziel * w + auf)
        ringe.append(Q)
    ringe = np.array(ringe); k = len(L); base = nn
    # Normalen aus dem Netz der Ringe
    du = np.roll(ringe, -1, 1) - np.roll(ringe, 1, 1); dv = np.gradient(ringe, axis=0); NN = np.cross(du, dv); NN /= np.linalg.norm(NN, axis=2, keepdims=True) + 1e-12
    vz = np.sign((NN[2] * rn).sum(1).mean()); NN *= vz; NN[0] = D['nrm'][L]
    for j in range(len(RG)):
        for kk in D:
            x = D[kk][L].copy()
            if kk == 'pos': x = ringe[j]
            if kk == 'nrm': x = NN[j]
            if kk == 'rest': x[:, 0] = 0; x[:, 1] = cw0 + (0.046 - cw0) * RG[j][0]
            neuV[kk].append(x)
    for j in range(len(RG) - 1):
        for i in range(k):
            a, d, e, g = base + j * k + i, base + j * k + (i + 1) % k, base + (j + 1) * k + i, base + (j + 1) * k + (i + 1) % k
            t1, t2 = (a, e, d), (d, e, g)
            neuI += [t1, t2] if vz * 1 < 0 else [t1[::-1], t2[::-1]]
    nn += len(RG) * k
if '--schreiben' in sys.argv and neuI:
    I2 = np.r_[I[~weg], np.array(neuI)]; V2 = {k: np.r_[D[k], np.concatenate(neuV[k]).astype(ART[k][0])] for k in D}
    be = np.unique(I2); um = np.full(nn, -1); um[be] = np.arange(len(be)); I2 = um[I2]; body = b''; H = dict(h); H['nv'] = len(be); H['ni'] = I2.size; H['i32'] = bool(len(be) > 65535)
    for k in D:
        body += b'\0' * (-len(body) % 4); H[k] = len(body); body += V2[k][be].astype(ART[k][0]).tobytes()
    body += b'\0' * (-len(body) % 4); H['idx'] = len(body); body += I2.astype('<u4' if H['i32'] else '<u2').tobytes()
    J = json.dumps(H, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4); open(p, 'wb').write(struct.pack('<I', len(J)) + J + body); print('geschrieben', len(B), '->', 4 + len(J) + len(body), 'Dreiecke', len(I), '->', len(I2))
