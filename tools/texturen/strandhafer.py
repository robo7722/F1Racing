"""Strandhafer für die Dünen in Zandvoort: vier Büschel auf Magenta (eigene, erzeugte Vorlage) in Farbe und Maske trennen.
Aufruf: python3 tools/texturen/strandhafer.py <vorlage.png>   ->  textures/strandhafer_farbe.jpg, textures/strandhafer_maske.jpg"""
import sys
import numpy as np
from PIL import Image

def weich(z, r):
    for ax in (0, 1):
        n = z.shape[ax]; c = np.concatenate([np.zeros_like(z.take([0], ax)), z.cumsum(ax)], ax)
        o = np.minimum(np.arange(n) + r + 1, n); u = np.maximum(np.arange(n) - r, 0)
        z = (c.take(o, ax) - c.take(u, ax)) / (2 * r + 1)
    return z

a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
k = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1]) / 255, 0, 1)
al = np.clip((1 - k - .12) / .6, 0, 1)
A = np.clip(1 - k, .05, 1)[..., None]
f = np.clip((a - np.array([255., 0, 255.]) * (1 - A)) / A, 0, 255)
ex = np.clip(np.minimum(f[..., 0], f[..., 2]) - f[..., 1], 0, 255); f[..., 0] -= ex; f[..., 2] -= ex
g = f[..., 1]; f[..., 0] = np.clip(f[..., 0], .78 * g, 1.24 * g); f[..., 2] = np.clip(f[..., 2], .4 * g, .74 * g)   # rosa und blaue Reste des Hintergrunds aus den Halmen nehmen
W, H = 512, 256
farb, mask = Image.new('RGB', (1024, 512)), Image.new('L', (1024, 512))
for i, (x0, y0, x1, y1) in enumerate([(0, 0, 640, 350), (640, 0, 1280, 350), (0, 360, 640, 694), (640, 360, 1280, 694)]):
    c, q = f[y0:y1, x0:x1], al[y0:y1, x0:x1].copy()
    w = (q > .75).astype(float); res, offen = c.copy(), w == 0   # Farbe unter der Maske weiterlaufen lassen
    for r in (2, 5, 12, 30, 90):
        n = weich(w, r); t = offen & (n > .002)
        for ch in range(3): res[..., ch][t] = (weich(c[..., ch] * w, r) / np.maximum(n, 1e-6))[t]
        offen &= ~(n > .002)
    res[offen] = [110, 112, 80]; q[:3] = 0; q[:, :3] = 0; q[:, -3:] = 0
    ort = ((i % 2) * W, (i // 2) * H)
    farb.paste(Image.fromarray(np.clip(res, 0, 255).astype('u1')).resize((W, H), Image.LANCZOS), ort)
    m = np.clip(np.asarray(Image.fromarray((q * 255).astype('u1')).resize((W, H), Image.LANCZOS)).astype(float) * 1.45, 0, 255); m[:2] = 0
    mask.paste(Image.fromarray(m.astype('u1')), ort)
farb.save('textures/strandhafer_farbe.jpg', quality=86); mask.save('textures/strandhafer_maske.jpg', quality=88)
print('Mittelwert', np.asarray(farb).reshape(-1, 3).mean(0))
