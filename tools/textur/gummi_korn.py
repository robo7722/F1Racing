"""Gummi der Reifen: richtungsloses Korn (Poren, Krümel), nahtlos, ohne Streifen.
   python tools/textur/gummi_korn.py [Ziel]   links raue Lauffläche, rechts fast glatt (Flanke, neuer Reifen)"""
import sys
import numpy as np
from PIL import Image

N = 512
rng = np.random.default_rng(27)
fx = np.fft.fftfreq(N) * N
R = np.hypot(*np.meshgrid(fx, fx))


def band(lo, hi):
    """Rauschen in einem Ring von Frequenzen: in jede Richtung gleich, an den Rändern nahtlos"""
    f = np.fft.fft2(rng.standard_normal((N, N))) * np.exp(-(R / hi) ** 2) * (1 - np.exp(-(R / lo) ** 2))
    a = np.real(np.fft.ifft2(f))
    return a / a.std()


def licht(h):
    """Höhe von schräg oben beleuchtet"""
    return (h - np.roll(h, 2, 0)) * .8 + (h - np.roll(h, 2, 1)) * .5


h = band(6, 40) * .9 + band(30, 110) * .7 - np.clip(band(20, 60) - 1.1, 0, None) * 2.2 + np.clip(band(14, 34) - 1.3, 0, None) * 2.8
l = licht(h)
rau = .5 + l / l.std() * .13 + h / h.std() * .03
glatt = .5 + band(20, 90) * .012 + band(3, 10) * .008
bild = np.clip(np.hstack([rau, glatt]) * 255, 0, 255).astype(np.uint8)
Image.fromarray(bild, 'L').convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'textures/gummi.jpg', quality=88)
