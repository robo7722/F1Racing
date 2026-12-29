"""Sprite-Blatt für das Feuerwerk: textures/feuerwerk.png, vier Felder zu 128 px (Rot = Farbschein, Grün = weißglühender Kern).
0 Funke mit Schweif (Kopf in der Mitte, Schweif nach links), 1 Glitzerstern, 2 Blitz, 3 Knisterfunken.
    python tools/textur/feuerwerk.py
"""
import os, numpy as np
from PIL import Image

N = 128
y, x = (np.mgrid[0:N, 0:N] + .5) / N - .5
y = -y
rng = np.random.default_rng(7)
punkt = lambda px, py, s: np.exp(-((x - px) ** 2 + (y - py) ** 2) / s ** 2)

# 0: Kopf mit dünner werdendem, leicht glitzerndem Schweif
t = np.clip(-x / .47, 0, 1)
breite = .030 * (1 - t) + .007
schweif = np.where(x <= 0, np.exp(-(y / breite) ** 2) * (1 - t) ** 1.4, 0)
glitzer = .75 + .25 * np.interp(x[0], np.linspace(-.5, .5, 33), rng.random(33))[None, :]
komet = (schweif * glitzer + punkt(0, 0, .055) * .8, punkt(0, 0, .026) + schweif * (1 - t) ** 3 * .35)

# 1: vierstrahliger Stern mit kurzen Nebenstrahlen
def strahl(w, lang, dick):
    u = x * np.cos(w) + y * np.sin(w); v = -x * np.sin(w) + y * np.cos(w)
    return np.exp(-(v / dick) ** 2) * np.clip(1 - np.abs(u) / lang, 0, 1) ** 2
haupt = strahl(0, .46, .011) + strahl(np.pi / 2, .46, .011)
neben = strahl(np.pi / 4, .24, .008) + strahl(-np.pi / 4, .24, .008)
stern = (haupt + neben * .7 + punkt(0, 0, .09) * .55, punkt(0, 0, .035) + haupt * .25)

# 2: Blitz im Zentrum des Aufstiegs: weicher Schein mit vielen feinen Strahlen
r = np.hypot(x, y); w = np.arctan2(y, x)
zacken = np.interp(w, np.linspace(-np.pi, np.pi, 49), np.r_[rng.random(48), 0], period=2 * np.pi) ** 3
aussen = np.clip(1 - r / .48, 0, 1)
blitz = (aussen ** 2.5 * .6 + zacken * aussen ** 1.5, punkt(0, 0, .08))

# 3: Häufchen winziger Funken (Knistern)
rot = np.zeros_like(x); gruen = np.zeros_like(x)
for _ in range(11):
    a, d = rng.random() * 2 * np.pi, .36 * np.sqrt(rng.random())
    rot += punkt(d * np.cos(a), d * np.sin(a), .032); gruen += punkt(d * np.cos(a), d * np.sin(a), .013)
knister = (rot, gruen)

rand = np.clip((.5 - np.maximum(np.abs(x), np.abs(y))) / .04, 0, 1)
blatt = np.concatenate([np.stack([f[0] * rand, f[1] * rand, 0 * x], -1) for f in (komet, stern, blitz, knister)], 1)
ziel = os.path.join(os.path.dirname(__file__), '..', '..', 'textures', 'feuerwerk.png')
Image.fromarray((np.clip(blatt, 0, 1) * 255 + .5).astype(np.uint8)).save(ziel, optimize=True)
print(os.path.getsize(ziel), 'Bytes')
