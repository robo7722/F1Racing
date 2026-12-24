"""Streckenlinie einer Strecke durch die Mittellinie aus OpenStreetMap (ODbL) ersetzen (für Montréal gebaut: die alte Linie lag bis 40 m neben der echten Fahrbahn).
   python3 tools/gelaende/linie_osm.py <schlüssel in TRACK_HD> <linie.json [[x,z],…] geschlossen, Spielkoordinaten> <x,z der Startlinie>
Punkte alle 5 m, leicht geglättet; die Breite (hw) kommt vom gleichen Anteil der Runde der alten Linie. Schreibt index.html."""
import sys, json, numpy as np, pathlib
W = pathlib.Path(__file__).resolve().parents[2]; f = W / 'index.html'; s = f.read_text(encoding='utf-8')
key, lin, st = sys.argv[1:4]; P = np.array(json.load(open(lin)), float); P = P[:-1] if np.hypot(*(P[0] - P[-1])) < .1 else P
m = f'"{key}":'; i = s.index(m) + len(m); alt, n = json.JSONDecoder().raw_decode(s[i:]); hw = np.array(alt['hw'])
# zentripetale Catmull-Rom-Kurve durch die Knoten
Q = []; k = len(P)
for a in range(k):
    p = [P[(a + j) % k] for j in (-1, 0, 1, 2)]; t = [0]
    for j in range(3): t.append(t[-1] + max(1e-6, np.hypot(*(p[j + 1] - p[j]))) ** .5)
    for u in np.linspace(t[1], t[2], max(2, int(np.hypot(*(p[2] - p[1])) / .5) + 1))[:-1]:
        A = [(t[j + 1] - u) / (t[j + 1] - t[j]) * p[j] + (u - t[j]) / (t[j + 1] - t[j]) * p[j + 1] for j in range(3)]
        B = [(t[j + 2] - u) / (t[j + 2] - t[j]) * A[j] + (u - t[j]) / (t[j + 2] - t[j]) * A[j + 1] for j in range(2)]
        Q.append((t[2] - u) / (t[2] - t[1]) * B[0] + (u - t[1]) / (t[2] - t[1]) * B[1])
Q = np.array(Q)
def neu(Q, d):
    R = np.r_[Q, Q[:1]]; c = np.r_[0, np.cumsum(np.hypot(*np.diff(R, axis=0).T))]; m = round(c[-1] / d); t = np.arange(m) * c[-1] / m; return np.c_[np.interp(t, c, R[:, 0]), np.interp(t, c, R[:, 1])], c[-1]
R, L = neu(Q, 1); K = np.exp(-.5 * (np.arange(-15, 16) / 5) ** 2); K /= K.sum()   # Glättung über rund 5 m: Knicke der Karte weg, Kurven bleiben
R = np.c_[[np.convolve(np.r_[R[-15:, a], R[:, a], R[:15, a]], K, 'valid') for a in (0, 1)]].T
x, z = map(float, st.split(',')); R = np.roll(R, -int(np.argmin(np.hypot(R[:, 0] - x, R[:, 1] - z))), 0); R, L = neu(R, 5)
b = np.interp(np.arange(len(R)) / len(R), np.arange(len(hw) + 1) / len(hw), np.r_[hw, hw[0]])
alt['pts'] = [[round(a, 2), round(c, 2)] for a, c in R]; alt['hw'] = [round(v, 2) for v in b]
f.write_text(s[:i] + json.dumps(alt, separators=(',', ':')) + s[i + n:], encoding='utf-8'); print('Länge', round(L, 1), 'Punkte', len(R))
