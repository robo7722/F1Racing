# Baut textures/wz_bakglas.jpg (zwei Spiegelglasfassaden, Hotel mit Balkonen, Wohnturm) aus einem erzeugten 2x2-Bogen.
# Aufruf: python baku_glas.py <glas.png> <Zielordner>. Große Wolken- und Schattenflecken werden abgeschwächt, damit die Kachel nicht als Muster auffällt.
import sys
import numpy as np
from PIL import Image, ImageFilter
S = 512
b = Image.open(sys.argv[1]).convert('RGB'); q = b.width // 2
def feld(k, x0, x1, y0, y1): x, y = (k & 1) * q, (k >> 1) * q; return b.crop((x + x0, y + y0, x + x1, y + y1))
def raster(i, ax):   # Abstand der Sprossen (Pixel) aus der Autokorrelation
    g = np.asarray(i.convert('L'), np.float32).mean(ax); g = g - np.convolve(g, np.ones(61) / 61, 'same'); g = g[40:-40]
    a = [float((g[:-d] * g[d:]).mean()) for d in range(20, 80)]; return 20 + int(np.argmax(a)), g
def flach(i, st):    # tiefe Frequenzen um den Anteil st dämpfen
    a = np.asarray(i, np.float32); m = np.asarray(Image.fromarray(np.pad(a, ((q, q), (q, q), (0, 0)), 'reflect').astype('uint8')).filter(ImageFilter.GaussianBlur(70)), np.float32)[q:-q, q:-q]
    m = m[:a.shape[0], :a.shape[1]]; r = a * (1 - st) + a * (a.mean((0, 1)) / np.maximum(m, 4)) * st; return Image.fromarray(r.clip(0, 255).astype('uint8'))
L = []
for k in (0, 1):
    i = feld(k, 0, q, 0, q); px, _ = raster(i, 0); py, _ = raster(i, 1); print('Raster', k, px, py)
    L.append(flach(i, .72))
L += [feld(2, 0, q, 12, q - 4), feld(3, 40, q - 40, 40, q - 20)]
o = Image.new('RGB', (2 * S, 2 * S))
for k, i in enumerate(L): o.paste(i.resize((S, S), Image.LANCZOS), ((k & 1) * S, (k >> 1) * S))
o.save(sys.argv[2] + '/wz_bakglas.jpg', quality=88, optimize=True)
