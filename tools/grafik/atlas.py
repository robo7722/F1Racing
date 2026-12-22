"""Setzt aus den Foto-Vorlagen (ElevenLabs/Seedream, je 2048², 2×2-Raster) die Bildatlanten des Spiels zusammen.
Aufruf: python atlas.py <Ordner mit laub/nadel/palme/rinde/wand/dach/fenster.png> <Ordner textures>
Ergebnis: baum_farbe/baum_maske.jpg, palme_farbe/palme_maske.jpg, haus_material.jpg, haus_fenster.jpg"""
import sys, math, random
import numpy as np
from PIL import Image
SRC, OUT = sys.argv[1], sys.argv[2]
R = random.Random(7)
L = Image.LANCZOS
def q(name, i, mode='RGBA'):
    im = Image.open(f'{SRC}/{name}.png').convert(mode); return im.crop(((i % 2) * 1024, (i // 2) * 1024, (i % 2) * 1024 + 1024, (i // 2) * 1024 + 1024))
def cut(im):  # auf den Inhalt zuschneiden, Schattenreste (sehr dünne Deckung) weg
    a = np.array(im).astype(np.float32); al = np.clip((a[..., 3] - 70) / 130, 0, 1) * 255; mx = a[..., :3].max(-1); mn = a[..., :3].min(-1); al = al * np.clip((np.maximum((mx - mn) / np.maximum(mx, 1) * 6, (175 - mx) / 40)), 0, 1); a[..., 3] = al; im = Image.fromarray(a.astype(np.uint8)); return im.crop(im.split()[3].getbbox())
def shade(im, f, sat=1.0):
    a = np.array(im).astype(np.float32); l = a[..., :3].mean(-1, keepdims=True); a[..., :3] = np.clip((l + (a[..., :3] - l) * sat) * f, 0, 255); return Image.fromarray(a.astype(np.uint8))
def put(dst, im, cx, cy, size, rot, f=1.0, ay=0.5):
    """Zweig einsetzen: (cx, cy) = Ansatzpunkt; ay = Lage des Ansatzpunkts im Bild (1 = unten)"""
    k = size / max(im.size); s = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), L)
    pad = Image.new('RGBA', (2 * max(s.size),) * 2); c = pad.width // 2; pad.paste(s, (c - s.width // 2, int(c - s.height * ay))); pad = shade(pad.rotate(rot, Image.BICUBIC), f)
    dst.alpha_composite(pad, (0, 0)) if False else dst.paste(Image.alpha_composite(dst.crop((int(cx - c), int(cy - c), int(cx - c) + pad.width, int(cy - c) + pad.height)), pad), (int(cx - c), int(cy - c)))
def blur(a, r):   # Kasten-Weichzeichner (3 Durchgänge) für Kommazahlen, a = Höhe×Breite
    r = max(1, int(r))
    for _ in range(3):
        for ax in (0, 1):
            p = np.cumsum(np.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in (0, 1)], mode='edge'), axis=ax, dtype=np.float64); n = 2 * r + 1
            a = (np.take(p, range(n, p.shape[ax]), ax) - np.take(p, range(0, p.shape[ax] - n), ax)) / n
    return a
def dilate(rgba, fallback):
    a = np.array(rgba).astype(np.float32); al = a[..., 3:4] / 255; col = a[..., :3] * al; w = al.copy(); res = col.copy(); W = w.copy()
    for r in (2, 5, 12, 30):
        b = np.stack([blur(col[..., c], r) for c in range(3)], -1); bw = blur(w[..., 0], r)[..., None]
        m = (W < 0.02) & (bw > 0.004); res = np.where(m, b / np.maximum(bw, 1e-4), res); W = np.where(m, 1, W)
    res = np.where(al > 0.02, col / np.maximum(al, 1e-3), res); return np.where(W < 0.02, np.array(fallback, np.float32), res).clip(0, 255).astype(np.uint8), a[..., 3].astype(np.uint8)
laub = [cut(q('laub', i)) for i in range(4)]; nadel = [cut(q('nadel', i)) for i in range(4)]; palme = [cut(q('palme', i)) for i in range(4)]; rinde = [q('rinde', i, 'RGBA') for i in range(4)]
def spray(w, kinds, n, sz):
    """dichter, luftiger Zweigfächer aus vielen kleinen Trieben: hinten dunkel, vorn hell"""
    im = Image.new('RGBA', (w * 2, w * 2)); o = w // 2; pts = []
    for i in range(n):
        a = (i * 2.39996) % 6.28318 - 3.14159; r = w * 0.36 * math.sqrt((i + .5) / n) * R.uniform(.86, 1.08) * (0.88 if abs(a) > 2.2 else 1) * (R.uniform(.62, 1.16) if i > n * .55 else 1)
        if i > n * .55 and R.random() < .3: continue
        pts.append((r, a))
    pts.sort(key=lambda p: -p[0])   # äußere Triebe hinten
    for i, (r, a) in enumerate(pts):
        f = 0.5 + 0.55 * (i / n) ** 0.8 + R.uniform(-.08, .08); x = o + w / 2 + math.sin(a) * r; y = o + w * 0.51 - math.cos(a) * r * 0.95
        put(im, laub[R.choice(kinds)], x, y, w * sz * R.uniform(.8, 1.2), -math.degrees(a) * 0.9 + R.uniform(-30, 30), f, 0.62)
    im = im.crop((o, o, o + w, o + w)); a = np.array(im); m = 10; a[:m, :, 3] = a[-m:, :, 3] = 0; a[:, :m, 3] = a[:, -m:, 3] = 0; return Image.fromarray(a)
A = 2048; T = Image.new('RGBA', (A, A))
T.paste(spray(1024, [0, 3, 0], 46, 0.27), (0, 0)); T.paste(spray(1024, [2, 3, 1, 2, 0], 44, 0.27), (1024, 0))
# Fichtenast: Mittelast mit seitlichen Zweigen
w = 1024; F = Image.new('RGBA', (w * 2, w * 2)); o = w // 2
for t in np.linspace(0.62, 0.0, 9):
    for sd in (-1, 1): put(F, nadel[R.randrange(2)], o + w / 2, o + 20 + t * w, w * (0.50 - 0.24 * t) * R.uniform(.92, 1.08), sd * (58 - 22 * t), 0.72 + 0.3 * t + R.uniform(-.06, .06), 0.02)
put(F, nadel[0], o + w / 2, o + w * 0.52, w * 0.47, 0, 1.05, 0.02); put(F, nadel[1], o + w / 2, o + w * 0.2, w * 0.5, 0, 0.98, 0.02)
T.paste(F.crop((o, o, o + w, o + w)), (0, 1024))
w = 512; K = Image.new('RGBA', (w * 2, w * 2)); o = w // 2
for i in range(13):
    a = R.uniform(0, 6.283); r = w * 0.28 * math.sqrt((13 - i) / 13); put(K, nadel[2 + (i % 2)], o + w / 2 + math.cos(a) * r, o + w / 2 + math.sin(a) * r * .8, w * .5 * R.uniform(.85, 1.15), R.uniform(-40, 40), 0.55 + 0.5 * i / 13)
T.paste(K.crop((o, o, o + w, o + w)), (1024, 1024))
def full(im, s, f=1, sat=1): return shade(im.resize((s, s), L), f, sat)
T.paste(full(rinde[3], 256, 1.0, .8), (1536, 1024)); T.paste(full(shade(rinde[3], .8, .5), 256), (1792, 1024)); T.paste(full(rinde[1], 256, .95, .8), (1536, 1280)); T.paste(full(rinde[3], 256, .7), (1792, 1280))
B2 = Image.new('RGBA', (1024, 1024)); 
for i in range(9): put(B2, palme[2], 512 + R.uniform(-90, 90), 530 + R.uniform(-80, 80), 300 * R.uniform(.9, 1.2), R.uniform(-50, 50), .6 + .45 * i / 9)
T.paste(B2.crop((256, 256, 768, 768)), (1024, 1536)); T.paste(full(rinde[0], 512, .95, .8), (1536, 1536))
n8 = T.crop((0, 1024, 1024, 2048)); T.paste(shade(n8, .82, 1.25), (0, 1024))   # Fichte: satter und dunkler
c, m = dilate(T, (70, 82, 52)); Image.fromarray(c).save(f'{OUT}/baum_farbe.jpg', quality=84); Image.fromarray(m).save(f'{OUT}/baum_maske.jpg', quality=80)
P = Image.new('RGBA', (1024, 1024))
for i, x in ((0, 0), (1, 512)):   # Wedel längs auf volle Feldhöhe
    P.paste(palme[i].resize((490, 500), L), (x + 11, 6))
P.paste(full(rinde[2], 512, .95, .8), (0, 512)); C = Image.new('RGBA', (1024, 1024))
for i in range(14):
    a = R.uniform(-2.4, 2.4); r = 150 * math.sqrt(R.random()); put(C, palme[3], 512 + math.sin(a) * r, 540 - math.cos(a) * r, 230, -math.degrees(a) * .8, .75 + .3 * i / 14, .6)
P.paste(C.crop((256, 256, 768, 768)), (512, 512)); c, m = dilate(P, (92, 104, 70)); Image.fromarray(c).save(f'{OUT}/palme_farbe.jpg', quality=84); Image.fromarray(m).save(f'{OUT}/palme_maske.jpg', quality=80)
# --- Hausmaterial: 4×2 Felder à 512, auf Durchschnitt 128 normiert (die Farbe kommt aus dem Spiel), nahtlos gemacht ---
def period(a, lo):  # Zuschnitt, dessen gegenüberliegende Ränder am besten passen
    n = a.shape[0]; b = 24; best = min(range(int(n * lo), n - b), key=lambda k: np.abs(a[:b] - a[k:k + b]).mean()); return best
def seamless(im, lo=0.7):
    a = np.array(im.convert('RGB')).astype(np.float32); b = 24; f = np.linspace(0, 1, b)
    k = period(a, lo); t = a[:k].copy(); t[:b] = a[:b] * f[:, None, None] + a[k:k + b] * (1 - f)[:, None, None]; a = t.swapaxes(0, 1)
    k = period(a, lo); t = a[:k].copy(); t[:b] = a[:b] * f[:, None, None] + a[k:k + b] * (1 - f)[:, None, None]; print('Zuschnitt', t.shape); return t.swapaxes(0, 1)
def norm(a, contrast, flat):
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((512, 512), L); a = np.array(im).astype(np.float32); t = np.tile(a, (3, 3, 1)); lo = np.stack([blur(t[..., c], flat / 1.5) for c in range(3)], -1)[512:1024, 512:1024]
    d = a / np.maximum(lo, 1); return (128 * (1 + (d - 1) * contrast)).clip(0, 255).astype(np.uint8)
wa = [q('wand', i, 'RGB') for i in range(4)]; da = [q('dach', i, 'RGB') for i in range(4)]
da[1] = da[1].crop((20, 150, 1000, 1010)); da[3] = Image.open(f'{SRC}/dach.png').convert('RGB').crop((1030, 1790, 1284, 2044))
M = Image.new('RGB', (2048, 1024))
for i, (im, ct, fl, lo) in enumerate([(wa[0], .55, 60, .8), (wa[1], .95, 90, .7), (wa[2], .8, 70, .7), (wa[3], .7, 70, .7), (da[0], 1, 90, .6), (da[1], .9, 90, .6), (da[2], 1, 90, .6), (da[3], .8, 40, .8)]): M.paste(Image.fromarray(norm(seamless(im, lo), ct, fl)), ((i % 4) * 512, (i // 4) * 512))
M.save(f'{OUT}/haus_material.jpg', quality=84)
# --- Fenster: 8 Fenster à 256×512 ---
FR = [(22, 46, 372, 714), (410, 54, 746, 718), (790, 36, 1124, 728), (1172, 46, 1512, 740), (30, 798, 364, 1502), (422, 806, 728, 1500), (796, 808, 1120, 1500), (1180, 812, 1500, 1495)]
fe = Image.open(f'{SRC}/fenster.png').convert('RGB'); W = Image.new('RGB', (2048, 2048)); k = 2048 / 1536
def fen(im, box, n): W.paste(im.crop(tuple(int(v) for v in box)).resize((256, 512), L), ((n % 8) * 256, (n // 8) * 512))
for i, b in enumerate(FR): fen(fe, [v * k for v in b], i)   # 0–7 Mitteleuropa
XB = {'B': [(16, 24, 118, 240), (145, 22, 242, 243), (262, 30, 378, 236), (392, 22, 496, 228), (12, 266, 123, 492), (144, 274, 242, 484), (270, 280, 372, 478), (400, 282, 490, 482)],   # 8–15 Mittelmeer, Lateinamerika
      'C': [(8, 8, 126, 250), (134, 8, 253, 250), (262, 8, 380, 250), (388, 10, 505, 250), (8, 266, 124, 500), (134, 262, 253, 502), (260, 268, 380, 500), (388, 262, 505, 502)],   # 16–23 Golf, Japan, Singapur
      'D': [(6, 6, 128, 252), (131, 6, 253, 250), (260, 6, 380, 252), (386, 8, 508, 246), (8, 266, 126, 500), (132, 262, 254, 500), (258, 262, 380, 508), (388, 262, 508, 508)]}   # 24–31 USA/Australien, Niederlande, Belgien, Baku
for j, (n, L8) in enumerate(XB.items()):
    im = Image.open(f'{SRC}/fenster{n}.png').convert('RGB')
    for i, b in enumerate(L8): fen(im, [v * 4 for v in b], 8 + j * 8 + i)
W.save(f'{OUT}/haus_fenster.jpg', quality=84)
la = Image.open(f'{SRC}/laden.png').convert('RGB'); k = 2720 / 1024; Z = Image.new('RGB', (2048, 256))   # Erdgeschosse: Café, Laden, Rollladen, Haustür | Büro, Japan, Golf, Mexiko
for i in range(8): x = (i % 4) * 258; y = (i // 4) * 292; Z.paste(la.crop((int((x + 4) * k), int((y + 2) * k), int((x + 246) * k), int((y + (268 if i < 4 else 280)) * k))).resize((256, 256), L), (i * 256, 0))
Z.save(f'{OUT}/haus_laden.jpg', quality=86)
# --- Publikum: 3 Reihen à 12 m × 2 m, 170 Bildpunkte je Meter; leere Sitze, dazu sitzende und jubelnde Menschen ---
from PIL import ImageDraw
le = Image.open(f'{SRC}/leute.png').convert('RGBA'); cw, ch = 340, 384; PP = []
for i in range(32):
    yy = [(12, 366), (370, 722), (730, 1072), (1078, 1536)][i // 8]; im = le.crop(((i % 8) * cw, yy[0], (i % 8) * cw + cw, yy[1])); a = np.array(im).astype(np.float32); a[..., 3] = np.clip((a[..., 3] - 60) / 120, 0, 1) * 255; im = Image.fromarray(a.astype(np.uint8)); PP.append(im.crop(im.split()[3].getbbox()))
RH = 341; U = Image.new('RGBA', (2048, 1024)); ppm = 2048 / 12
for r in range(3):
    y1 = (r + 1) * RH if r < 2 else 1024; d = ImageDraw.Draw(U); xs = [1.25 + i * 0.5 for i in range(21)]; last = -1
    for x in xs: X = x * ppm; d.rounded_rectangle((X - 34, y1 - 84, X + 34, y1 + 8), 12, fill=(150, 156, 164, 255)); d.line((X - 30, y1 - 78, X + 30, y1 - 78), fill=(190, 195, 202, 255), width=4)
    R.shuffle(xs)
    for x in xs:
        if R.random() < .1: continue
        j = R.randrange(24) if R.random() < .86 else 24 + R.randrange(8)
        im = PP[j]; h = 1.02 * ppm if j < 24 else 1.42 * ppm; h *= R.uniform(.92, 1.06); s = im.resize((int(im.width * h / im.height), int(h)), L)
        if R.random() < .5 and j < 24: s = s.transpose(Image.FLIP_LEFT_RIGHT)
        X = int(x * ppm - s.width / 2 + R.uniform(-8, 8)); X = max(int(.9 * ppm), min(2046 - s.width, X)); y = y1 - s.height + 2; crop = U.crop((X, y, X + s.width, y1)); crop.alpha_composite(s.crop((0, 0, s.width, y1 - y))); U.paste(crop, (X, y))
c, m = dilate(U, (110, 112, 118)); Image.fromarray(c).save(f'{OUT}/publikum_farbe.jpg', quality=85); Image.fromarray(m).save(f'{OUT}/publikum_maske.jpg', quality=82)
