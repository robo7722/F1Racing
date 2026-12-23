"""Bereitet die ElevenLabs-Blätter (Seedream 5.5, 23.12.2026) auf: Planen, Boxenschilder/Bremstafeln, Reifenspuren.
Aufruf: python tools/texturen_strecke.py <Ordner mit den PNGs>  ->  textures/planen.jpg, schilder.jpg, spuren.jpg"""
import sys, random
import numpy as np
from PIL import Image, ImageFilter
Q = sys.argv[1] + '/'; Z = 'textures/'
o = Image.new('RGB', (1024, 2048))                       # 8 Planen 4:1: KAIROS VELOCE nordbank AERIS HELIOS + 3 Tafeln der Strecke
for k, n in enumerate(('plane1', 'plane2')):
    im = Image.open(Q + n + '.png').convert('RGB')
    for i in range(4): o.paste(im.crop((6, i * 504 + 14, 2042, i * 504 + 500)).resize((1024, 256), 3), (0, (k * 4 + i) * 256))
o.save(Z + 'planen.jpg', quality=86)
o = Image.new('RGB', (1024, 1792))                       # 12 Boxenschilder 8:1, darunter 3 Bremstafeln 3:2 (150, 100, 50)
H = 2048 / 6
for k, n in enumerate(('box1', 'box2')):
    im = Image.open(Q + n + '.png').convert('RGB')
    for i in range(6):
        y = i * (348 if k == 0 else 346); o.paste(im.crop((0, y + 26, 2048, y + 26 + 288)).resize((1024, 128), 3), (0, (k * 6 + i) * 128))
im = Image.open(Q + 'tafel.png').convert('RGB')
for i, (x, y) in enumerate(((0, 0), (1024, 0), (0, 1024))): o.paste(im.crop((x + 20, y + 160, x + 1004, y + 160 + 656)).resize((340, 227), 3), (i * 341, 1536))
o.save(Z + 'schilder.jpg', quality=88)
def glatt(n):                                            # Grau, Untergrund auf reines Weiß
    im = Image.open(Q + n + '.png').convert('L').resize((1024, 1024), 3); a = np.asarray(im, float); w = np.percentile(a, 88); return np.clip((w - 6 - a) / (w - 6 - 25), 0, 1)
L = glatt('linie')                                       # Ideallinie: gerade ziehen, längs verwischen, unten in oben überblenden
prof = L.mean(0); sp = np.stack([np.asarray(Image.fromarray(L[:, x].astype('float32')[:, None])).ravel() for x in range(1024)], 1)
k = 61; pad = np.pad(sp, ((k, k), (0, 0)), 'wrap'); cs = np.cumsum(pad, 0); vw = (cs[2 * k:] - cs[:-2 * k]) / (2 * k); vw = vw[:1024]
L2 = vw * .75 + sp * .25; b = 200; t = np.linspace(0, 1, b)[:, None]; L2[-b:] = L2[-b:] * (1 - t) + L2[:b][::-1] * t
u = np.linspace(0, 1, 1024); e = np.clip(np.minimum(u, 1 - u) / .14, 0, 1); L2 *= (e * e * (3 - 2 * e))[None]
G = glatt('spur'); k = 14; cs = np.cumsum(np.pad(G, ((k, k), (0, 0))), 0); G = np.clip((cs[2 * k:] - cs[:-2 * k])[:1024] / (2 * k) * 1.25, 0, 1)   # Slicks haben kein Profil: Stollenmuster längs verwischen
random.seed(5); K = np.zeros((1024, 1024))
B = [(88, 25, 132, 172), (200, 22, 243, 160), (298, 22, 360, 170), (403, 30, 460, 170), (32, 176, 92, 332), (134, 174, 192, 330), (232, 184, 288, 332), (332, 170, 382, 316), (432, 172, 486, 322), (58, 342, 115, 490), (173, 346, 220, 486), (284, 334, 342, 488), (392, 336, 450, 492)]
for n, (x0, y0, x1, y1) in enumerate(B + B[:4]):
    c = G[y0 * 2:y1 * 2, x0 * 2:x1 * 2]; h = random.randint(170, 430); w = int((x1 - x0) * random.uniform(3.6, 4.4)); d = np.asarray(Image.fromarray((c * 255).astype('uint8')).resize((w, h), 3), float) / 255
    f = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / (h * .3), 0, 1)[:, None]; d = np.clip(d - .06, 0, 1) * f * random.uniform(.35, .95); d = d[:, ::random.choice((1, -1))]
    X = int(random.uniform(.06, .94) * 1024 - w / 2); Y = random.randint(0, 1023); xs = max(0, X); xe = min(1024, X + w); ys = (np.arange(h) + Y) % 1024
    K[ys, xs:xe] = np.maximum(K[ys, xs:xe], d[:, xs - X:xe - X])
o = Image.new('L', (1024, 1024)); o.paste(Image.fromarray((L2 / max(L2.max(), .01) * 255).clip(0, 255).astype('uint8')).resize((512, 1024), 3), (0, 0)); o.paste(Image.fromarray((K * 255).astype('uint8')).resize((512, 1024), 3), (512, 0)); o.save(Z + 'spuren.jpg', quality=88)
