# Baut textures/wz_bakphil.jpg (Philharmonie Baku) aus einem erzeugten 2x2-Bogen.
# Aufruf: python baku_phil.py <atlas.png> <Zielordner>. Feld 0 gelber Fugenputz, 1 heller Stuck, 2 Blendbogen, 3 Holzerker.
import sys
import numpy as np
from PIL import Image, ImageFilter
S = 512
im = Image.open(sys.argv[1]).convert('RGB'); z = sys.argv[2]
def naht(a, rx, ry):   # Rand weich überblenden: danach kachelt das Feld
    a = np.asarray(a, np.float32)
    for ax, r in ((1, rx), (0, ry)):
        if not r: continue
        a = np.moveaxis(a, ax, 0); n = int(len(a) * r); w = np.linspace(0, 1, n)[:, None, None]
        a = np.concatenate([a[-n:] * (1 - w) + a[:n] * w, a[n:-n]]); a = np.moveaxis(a, 0, ax)
    return a
def flach(a, st, r):   # große Flecken abschwächen, Fugen und Risse bleiben
    g = np.asarray(Image.fromarray(a.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)), np.float32)
    zeile = np.median(a, axis=1, keepdims=True); gz = np.median(g, axis=1, keepdims=True)
    return a + (gz - g) * st
b = lambda a: Image.fromarray(a.clip(0, 255).astype('uint8')).resize((S, S), Image.LANCZOS)
# Putz: nur die Zeilen 0..3 ohne Flecken (obere drei Lagen genau ganze Fugenabstände), Flecken dadurch weg
p = np.asarray(im.crop((4, 0, 506, 252)), np.float32); p = np.concatenate([p, p[:, ::-1]], 0)
m = np.median(p, axis=(0, 1)); p = m + (p - m) * .55; p = flach(p, .55, 26);   # Fugen am Haus sind nur zart
p = naht(p, .08, 0)
s = flach(np.asarray(im.crop((520, 92, 1012, 470)), np.float32), .7, 22); s = naht(s, .1, .1)
L = [b(p), b(s), im.crop((26, 518, 490, 1000)).resize((S, S), Image.LANCZOS), im.crop((520, 518, 1020, 1022)).resize((S, S), Image.LANCZOS)]
o = Image.new('RGB', (2 * S, 2 * S))
for k, i in enumerate(L): o.paste(i, ((k & 1) * S, (k >> 1) * S))
o.save(z + '/wz_bakphil.jpg', quality=88, optimize=True)
print([tuple(int(v) for v in np.asarray(i).reshape(-1, 3).mean(0)) for i in L])
