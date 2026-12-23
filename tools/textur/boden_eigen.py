"""Eigene Bodentexturen (ElevenLabs/Seedream 5.5, 23.12.2026) kachelbar machen und Normal Maps ableiten.
Aufruf: python tools/textur/boden_eigen.py <Ordner mit den 2048er PNG> [Name ...]
Je Bild: Ausschnitt, Wolken entfernen, nahtlos über eine Naht kleinster Abweichung, Farbmittel wie die Vorgängertextur."""
import sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
N, O = 1024, 160
# Name: (Ausschnitt x, y, Wolkenradius, Zielmittel sRGB, Kontrast, Relief, feines Relief)
B = {'fein': (0, 0, 40, None, .8, .9), 'grob': (0, 0, 60, None, .7, 1.0), 'glatt': (0, 0, 40, None, 1.1, .8),
     'rand': (0, 0, 40, (70, 62, 53), .6, .35), 'kies': (0, 0, 90, (162, 134, 101), .9, 1.8), 'sand': (100, 860, 22, (165, 149, 111), 1.1, 1.8),
     'wiese': (400, 860, 50, (96, 109, 48), 1.0, 2.6), 'hecke': (400, 400, 90, (62, 84, 40), 1.0, 3.0)}
QUELLE = {'rand': 'fein'}   # Randasphalt: gleiche Aufnahme wie der Rennasphalt, dunkler abgelegt (alle Farbwerte im Spiel sind darauf abgestimmt)
KLEIN = {'wiese': 4, 'rand': 5, 'kies': 4, 'fein': 5, 'grob': 4, 'glatt': 2}   # Körnung: Quellbild um diesen Faktor verkleinern und aus zufälligen Stücken neu zusammensetzen (Steinchen sonst 5 cm groß)
def naht(a, b):  # a läuft aus, b läuft ein (H x O x 3): Schnitt mit kleinster Abweichung von oben nach unten
    e = gaussian_filter(((a - b) ** 2).sum(2), 1.0); H, W = e.shape; k = e.copy()
    for y in range(1, H):
        p = np.pad(k[y - 1], 1, constant_values=1e18); k[y] += np.minimum(np.minimum(p[:-2], p[1:-1]), p[2:])
    s = np.zeros(H, int); s[-1] = 8 + k[-1][8:W - 8].argmin()
    for y in range(H - 2, -1, -1):
        x0 = max(6, s[y + 1] - 1); s[y] = x0 + k[y][x0:min(W - 6, s[y + 1] + 2)].argmin()
    m = np.clip((np.arange(W)[None] - s[:, None]) / 5 + .5, 0, 1)[..., None]
    return a * (1 - m) + b * m
def kachel(I):  # (N+O)² -> N², rundum nahtlos
    J = I[:, :N].copy(); J[:, :O] = naht(I[:, N:N + O], I[:, :O]); K = J[:N].copy(); K[:O] = naht(J[N:N + O].transpose(1, 0, 2), J[:O].transpose(1, 0, 2)).transpose(1, 0, 2); return K
def quilt(I, M, b=220, o=40, R=np.random.default_rng(7)):  # Flickenteppich mit Nähten kleinster Abweichung
    Z = np.zeros((M + b, M + b, 3)); st = b - o; h, w = I.shape[:2]
    for y in range(0, M, st):
        for x in range(0, M, st):
            a, c = R.integers(0, h - b), R.integers(0, w - b); P = I[a:a + b, c:c + b]; P = np.rot90(P, R.integers(0, 4)).copy()
            if x: P[:, :o] = naht(Z[y:y + b, x:x + o], P[:, :o]) if not y else np.concatenate([P[:o, :o], naht(Z[y + o:y + b, x:x + o], P[o:, :o])])
            if y: P[:o] = naht(Z[y:y + o, x:x + b].transpose(1, 0, 2), P[:o].transpose(1, 0, 2)).transpose(1, 0, 2)
            if x and y: P[:o, :o] = Z[y:y + o, x:x + o] * .5 + P[:o, :o] * .5
            Z[y:y + b, x:x + b] = P
    return Z[:M, :M]
q = sys.argv[1]; nur = sys.argv[2:] or list(B)
for n in nur:
    x, y, r, ziel, kon, rel = B[n]; M = N + O; x, y = min(x, 2048 - M), min(y, 2048 - M)
    im = Image.open(os.path.join(q, QUELLE.get(n, n) + '.png')).convert('RGB'); f = KLEIN.get(n, 1)
    I = np.asarray(im.resize((2048 // f,) * 2, Image.LANCZOS) if f > 1 else im, float); I = I if f > 1 else I[y:y + M, x:x + M]
    I = I - np.stack([gaussian_filter(I[..., c], r) for c in range(3)], 2); I = kachel(quilt(I, M) if f > 1 else I)
    m = np.array(ziel if ziel else (118, 118, 118), float); I = np.clip(I * kon + m, 0, 255)
    Image.fromarray(I.astype('uint8')).save(f'textures/eigen_{n}.jpg', quality=86)
    L = I.mean(2); h = gaussian_filter(L, 1.0, mode='wrap') * .6 + gaussian_filter(L, 3, mode='wrap') * .4; h /= max(1, L.std())
    dx, dy = np.roll(h, -1, 1) - np.roll(h, 1, 1), np.roll(h, -1, 0) - np.roll(h, 1, 0); v = np.stack([-dx * rel * .5, dy * rel * .5, np.ones_like(h)], 2); v /= np.linalg.norm(v, axis=2, keepdims=True)
    Image.fromarray(((v * .5 + .5) * 255).astype('uint8')).save(f'textures/eigen_{n}_n.jpg', quality=88)
    print(n, os.path.getsize(f'textures/eigen_{n}.jpg') // 1000, os.path.getsize(f'textures/eigen_{n}_n.jpg') // 1000, 'kB')

# Randbelag: einfarbige Körnung (bunte Körnchen wirkten aus der Nähe braun), Kontrast 65 %
if not sys.argv[2:] or 'rand' in sys.argv[2:]:
    import numpy as _n
    from PIL import Image as _I
    _p = 'textures/eigen_rand.jpg'; _a = _n.asarray(_I.open(_p).convert('RGB')).astype(float); _m = _a.mean((0, 1)); _l = _a.mean(2) / _a.mean()
    _I.fromarray(((1 + (_l - 1) * .65)[..., None] * _m).clip(0, 255).astype('uint8')).save(_p, quality=92)
