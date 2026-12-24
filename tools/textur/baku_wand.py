# Baut textures/wz_bakwand.jpg (Mauerwerk) und textures/wz_bakhaus.jpg (Fassaden) aus zwei erzeugten 2x2-Bögen.
# Aufruf: python baku_wand.py <wand.png> <haus.png> <Zielordner>. Felder 512 px, Ränder nahtlos überblendet.
import sys
import numpy as np
from PIL import Image
S = 512
def feld(im, k, x0=0, x1=1, y0=0, y1=1):
    q = im.width // 2; x, y = (k & 1) * q, (k >> 1) * q
    return im.crop((int(x + x0 * q), int(y + y0 * q), int(x + x1 * q), int(y + y1 * q)))
def naht(im, rx, ry):   # Rand überlappen und weich überblenden: danach kachelt das Feld
    a = np.asarray(im, np.float32)
    for ax, r in ((1, rx), (0, ry)):
        if not r: continue
        a = np.moveaxis(a, ax, 0); n = int(len(a) * r); w = np.linspace(0, 1, n)[:, None, None]
        a = np.concatenate([a[-n:] * (1 - w) + a[:n] * w, a[n:-n]]); a = np.moveaxis(a, 0, ax)
    return Image.fromarray(a.clip(0, 255).astype('uint8'))
def bogen(L, ziel):
    o = Image.new('RGB', (2 * S, 2 * S))
    for k, i in enumerate(L): o.paste(i.resize((S, S), Image.LANCZOS), ((k & 1) * S, (k >> 1) * S))
    o.save(ziel, quality=88, optimize=True); print(ziel, [tuple(np.asarray(i).reshape(-1, 3).mean(0).round()) for i in L])
w, h = (Image.open(p).convert('RGB') for p in sys.argv[1:3]); z = sys.argv[3]
# halbe Bögen haben am Trennstrich wenige Pixel Übergang: innen 1 % abschneiden
bogen([naht(feld(w, 0, .01, .99, .01, .99), .04, .04), naht(feld(w, 1, .01, .99, .01, .99), .06, .06),
       feld(w, 2, .104, .884, .055, .915), naht(feld(w, 3, .01, .99, .012, .985), .02, 0)], z + '/wz_bakwand.jpg')
c = np.asarray(feld(h, 2)).copy(); q = c.shape[0]; b = int(.064 * q)   # halbes Klimagerät am linken Rand durch Putz ersetzen
u = c[:, int(.186 * q):int(.186 * q) + b]; g = np.linspace(1, 0, b)[None, :, None] ** .5; c[:, :b] = (u * g + c[:, :b] * (1 - g)).astype('uint8')
c[int(.05 * q):int(.17 * q), :b] = u[int(.05 * q):int(.17 * q)]; c[int(.38 * q):int(.5 * q), :b] = u[int(.38 * q):int(.5 * q)]
bogen([feld(h, 0, .004, .984, .0, .995), feld(h, 1, .016, 1, .01, .995), Image.fromarray(c).crop((int(.004 * q), int(.01 * q), int(.984 * q), int(.99 * q))),
       feld(h, 3, .026, .966, .06, .985)], z + '/wz_bakhaus.jpg')
