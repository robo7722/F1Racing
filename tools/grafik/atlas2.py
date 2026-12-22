"""Zweiter Satz Foto-Atlanten (v3.10): Himmel, Banden, Gras. Aufruf: python atlas2.py <Ordner mit Vorlagen> <Ordner textures>
wolken_a.jpg  Haufenwolken als Panorama (Grau = Deckung und Licht, nahtlos in der Breite, unten = Horizont)
wolken_b.jpg  hohe Wolken, in beide Richtungen kachelbar
bande.jpg     5 Reihen à 1024×256: Leitplanke, Beton, Reifenstapel, Werbeplane, Reifenprofil (4 m × 1 m, nahtlos in der Breite)
bande_n.jpg   Normalenkarte dazu
gras_farbe/gras_maske.jpg  4 Reihen à 1024×128 Grasbüschel (kurz, lang, trocken, Wiesenrand), Enden auslaufend"""
import sys, numpy as np
from PIL import Image
SRC, OUT = sys.argv[1], sys.argv[2]; L = Image.LANCZOS
ld = lambda n, m='RGB': np.array(Image.open(f'{SRC}/{n}.png').convert(m)).astype(np.float32)
def sv(a, n, q=84): Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(f'{OUT}/{n}.jpg', quality=q); print(n, a.shape)
def rs(a, w, h): return np.array(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((w, h), L)).astype(np.float32)
def wrap(a, b, ax=1):   # letzte b Pixel in den Anfang überblenden
    a = a.swapaxes(0, ax); n = a.shape[0] - b; f = np.linspace(0, 1, b); f = (f * f * (3 - 2 * f)).reshape((-1,) + (1,) * (a.ndim - 1)); t = a[:n].copy(); t[:b] = a[:b] * f + a[n:] * (1 - f); return t.swapaxes(0, ax)
def blurx(a, r, ax):
    for _ in range(3):
        p = np.cumsum(np.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in range(a.ndim)], mode='wrap' if ax == 1 else 'edge'), axis=ax, dtype=np.float64); n = 2 * r + 1; a = (np.take(p, range(n, p.shape[ax]), ax) - np.take(p, range(0, p.shape[ax] - n), ax)) / n
    return a
# --- Himmel ---
A = ld('wolkenA', 'L')[0:1420]; sv(rs(wrap(np.clip(A - 8, 0, 255) * 1.06, 260), 2048, 1024), 'wolken_a', 86)
B = ld('wolkenB', 'L')[60:1400]; sv(rs(wrap(wrap(np.clip(B - 14, 0, 255) * 1.1, 420), 380, 0), 1024, 512), 'wolken_b', 84)
# --- Banden ---
b = ld('bande'); rows = [b[4:508], b[520:1012], b[1024:1532], b[1548:2044], None]
t = b[1200:1296, 560:820]; rows[4] = np.tile(wrap(t, 60), (1, 4, 1))
out, nor = [], []
for i, r in enumerate(rows):
    r = wrap(r, 90 if i != 4 else 20); r = rs(r, 1024, 256)
    if i in (1, 3): m = blurx(blurx(r.mean(-1), 120, 1), 60, 0)[..., None]; r = r / np.maximum(m, 1) * (150 if i == 1 else 222)   # Helligkeit ausgleichen
    if i == 3: r = 222 + (r - 222) * .55
    g = r.mean(-1); h = (g - blurx(blurx(g, 24, 1), 24, 0)) / 255
    if i == 0:   # drei W-Profile: Höhe aus der Form statt aus dem Licht im Foto
        y = (np.arange(256) + .5) / 256 * 3 % 1; h = h * .4 + (np.abs(np.sin(y * np.pi * 2)) * (y > .04) * (y < .96))[:, None] * 5; r = r * .9 + 26
    k = [1.0, 6, 9, 5, 7][i]; dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = np.gradient(h, axis=0) * 2 * k
    n = np.stack([-dx, dy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); out.append(r); nor.append(n * 127.5 + 127.5)
sv(np.concatenate(out), 'bande', 86); sv(np.concatenate(nor), 'bande_n', 88)
# --- Grasbüschel ---
g = ld('gras', 'RGBA'); a = g[..., 3].mean(1) > 6; ed = np.flatnonzero(np.diff(np.concatenate([[0], a.astype(int), [0]]))); seg = [(p, q) for p, q in zip(ed[::2], ed[1::2]) if q - p > 150]; print('Reihen', seg)
C, M = np.zeros((512, 1024, 3), np.float32), np.zeros((512, 1024), np.float32); rnd = np.random.default_rng(4)
for i, (y0, y1) in enumerate(seg[:4]):
    s = g[y0:y1 - 10]; xs = np.flatnonzero(s[..., 3].mean(0) > 20); s = s[:, xs[0] + 10:xs[-1] - 10]; al = s[..., 3:4] / 255
    im = Image.fromarray(s.astype(np.uint8)).resize((1024, 128), L); s = np.array(im).astype(np.float32)
    for half in (0, 1):   # je zwei Büschel zu 512: zum Rand hin wachsen die Halme niedriger
        x = np.arange(512); e = np.clip(np.sin((x + .5) / 512 * np.pi), 0, 1) ** .5; e = np.clip(e + np.convolve(rnd.normal(0, .5, 512), np.ones(9) / 9, 'same') * (1 - e) * .8, .0, 1)
        for c in x: d = int((1 - e[c]) * 120); col = s[:128 - d, half * 512 + c]; C[i * 128 + d:(i + 1) * 128, half * 512 + c] = col[:, :3]; M[i * 128 + d:(i + 1) * 128, half * 512 + c] = col[:, 3]
    k = slice(i * 128, i * 128 + 128); w = M[k][..., None] / 255; mean = (C[k] * w).sum((0, 1)) / w.sum(); C[k] = C[k] * w + mean * (1 - w)
sv(C, 'gras_farbe', 86); sv(M, 'gras_maske', 82)
# --- Fangzaun: Drahtgitter mit Spannseilen, Kachel 4 m × 1,6 m ---
z = ld('zaun', 'RGBA'); r = z[:960, :, 3].mean(1); ys = np.flatnonzero(r > 12); z = z[ys[0]:ys[-1]]; pk = z[..., 3].mean(1); top = int(np.argmax(pk[:60])); bot = len(pk) - 60 + int(np.argmax(pk[-60:])); z = z[top:bot]
best = min(((np.abs(z[:, x0:x0 + 14] - z[:, x1:x1 + 14]).mean(), x0, x1) for x0 in range(4, 120, 2) for x1 in range(1900, 2030, 2)))
z = wrap(z[:, best[1]:best[2] + 14], 14); al = z[..., 3:4] / 255; mean = (z[..., :3] * al).sum((0, 1)) / al.sum(); z[..., :3] = z[..., :3] * al + mean * (1 - al); z = rs(z, 1024, 448); print('Zaun Naht', best)
sv(z[..., :3], 'zaun_farbe', 84); sv(z[..., 3] * 1.15, 'zaun_maske', 84)
# --- Kerb-Lack: weiß, mit Abplatzern und Gummispuren (Farbe kommt aus dem Spiel), 3 m × 3 m ---
k = ld('boden')[1090:2040, 10:1010]; m = blurx(blurx(k.mean(-1), 90, 1), 90, 0)[..., None]; k = wrap(wrap(k / np.maximum(m, 1) * 226, 130), 130, 0); sv(226 + (rs(k, 512, 512) - 226) * .8, 'lack', 84)
# --- Lenkrad: Frontfoto, Umgebung mit dunklem Carbon gefüllt, LED-Reihe und Display geschwärzt (zeichnet das Spiel) ---
w = ld('lenkrad', 'RGBA'); al = w[..., 3:4] / 255; w = w[..., :3] * al + np.array([20, 21, 23]) * (1 - al); w[52:104, 1000:1722] = 14; w[122:606, 996:1730] = 8
# oben das Foto (für die erhabenen Knöpfe), unten dieselbe Platte OHNE Knöpfe (sonst schauen die fotografierten Knöpfe unter den modellierten hervor)
KN = [(205, 165, 2, -7, 105), (252, 163, 14, 16, 115), (300, 163, 17, 5, 106), (125, 45, -8, 22, 99), (145, 63, 0, -7, 97), (154, 104, 13, 7, 97), (366, 61, -11, 8, 98), (386, 43, 10, 35, 99), (352, 105, 12, 1, 100), (155, 174, 22, 1, 102), (184, 200, -2, 2, 106), (219, 205, 4, -9, 102), (255, 208, -5, 3, 105), (289, 206, 5, -17, 102), (325, 200, -3, 4, 106), (348, 175, 27, -9, 104), (97, 37, 0, -1, 100), (415, 37, 0, -1, 100)]
# Druckknöpfe gerade richten: Sockelring und Kappe haben im Foto verschiedene Mitten (Kamera schräg), dadurch schien jeder Knopf woandershin zu zeigen.
# Kappe auf die Ringmitte verschieben, Ring und Kante rundum gleich (Median über den Winkel). (Raster x, y, Ringmitte x, y, Ringradius, Kappenmitte x, y, Kappenradius; Ausschnitt 250 Punkte)
KG = [(125, 45, 117, 147, 99, 110, 135, 61), (145, 63, 125, 118, 97, 119, 107, 64), (154, 104, 138, 132, 97, 131, 126, 63), (366, 61, 114, 133, 98, 119, 127, 66), (386, 43, 135, 160, 99, 138, 157, 66), (352, 105, 137, 126, 100, 140, 120, 63), (155, 174, 147, 126, 101, 140, 125, 64), (184, 200, 123, 127, 105, 117, 123, 66), (219, 205, 129, 116, 101, 120, 116, 74), (255, 208, 120, 128, 104, 119, 125, 68), (289, 206, 130, 108, 101, 126, 108, 74), (325, 200, 122, 129, 105, 125, 125, 68), (348, 175, 152, 116, 103, 158, 115, 64), (97, 37, 125, 124, 104, 120, 133, 72), (415, 37, 125, 124, 104, 128, 133, 72)]
def hol(im, x, y):
    x = np.clip(x, 0, im.shape[1] - 1.001); y = np.clip(y, 0, im.shape[0] - 1.001); i = x.astype(int); j = y.astype(int); u = (x - i)[..., None]; v = (y - j)[..., None]
    return (im[j, i] * (1 - u) + im[j, i + 1] * u) * (1 - v) + (im[j + 1, i] * (1 - u) + im[j + 1, i + 1] * u) * v
w0 = w.astype(float).copy(); w = w.astype(float); yy, xx = np.mgrid[:w.shape[0], :w.shape[1]]
for x, y, ax, ay, ro, bx, by, rc in KG:
    q = 250 / 150; X, Y = x * 5.3125, y * 5.3125; A = np.array([X + (ax - 125) / q, Y + (ay - 125) / q]); B = np.array([X + (bx - 125) / q, Y + (by - 125) / q]); ro /= q; rc /= q
    rr = np.arange(0, ro * 1.03, .5); an = np.linspace(0, 2 * np.pi, 180, endpoint=False); pr = []
    for r_ in rr: k = np.clip((r_ - rc) / (ro - rc), 0, 1); c = B + (A - B) * k; pr.append(np.median(hol(w0, c[0] + r_ * np.cos(an), c[1] + r_ * np.sin(an)), 0))
    pr = np.array(pr); dx, dy = xx - A[0], yy - A[1]; d = np.hypot(dx, dy); m = d < ro * 1.02; ring = np.stack([np.interp(d[m], rr, pr[:, c]) for c in range(3)], -1); kap = hol(w0, B[0] + dx[m], B[1] + dy[m]); f = np.clip((d[m] / rc - .8) / .1, 0, 1)[:, None]; w[m] = kap * (1 - f) + ring * f
p = w.copy(); fl = np.tile(w[612:662, 1040:1690], (40, 6, 1))[:w.shape[0], :w.shape[1]]; yy, xx = np.mgrid[:w.shape[0], :w.shape[1]]
for i, (x, y, dx, dy, r) in enumerate(KN):
    q = 250 / 260 if i < 3 else 250 / 150; d = np.hypot(xx - x * 5.3125 - dx / q, yy - y * 5.3125 - dy / q) / (r / q); f = np.clip((1.2 - d) / .1, 0, 1)[..., None]; p = p * (1 - f) + fl * .8 * f
sv(np.concatenate([rs(w, 1360, 768), rs(p, 1360, 768)]), 'lenkrad', 88)
# --- Reifengummi: links Lauffläche mit Körnung, rechts Flanke; Lichtverlauf heraus, Mittel 128, kachelbar ---
g = ld('gummi'); out = []
for c, k in [(g[120:1000, 420:1640], 1.0), (g[1060:1960, 420:1640], 1.0)]:
    m = c.mean(-1); f = blurx(blurx(m, 70, 1), 70, 0); m = 128 + (m / f - 1) * 128 * k; out.append(rs(wrap(wrap(m, 110), 110, 0), 512, 512))
sv(np.concatenate(out, 1), 'gummi', 86)
# --- Handschuh: links Strick, rechts Wildleder mit Noppen, auf Mittelwert 128 ---
t = ld('stoff'); out = []
for c, k in [(t[20:1000, 20:1000], 1.5), (t[330:800, 1060:1530], 1.2)]:
    g = c.mean(-1); m = blurx(blurx(g, 60, 1), 60, 0); g = wrap(wrap(128 + (g / m - 1) * 128 * k, 70), 70, 0); out.append(rs(g, 512, 512))
sv(np.concatenate(out, 1), 'handschuh', 86)
# --- Boxen: 8 Garagenöffnungen (4×2 à 512), nur das Innere, Rahmen baut das Spiel als Geometrie ---
g = ld('garage'); out = np.zeros((1024, 2048, 3), np.float32)
for i, (x0, x1, y0, y1) in enumerate([(20, 318, 48, 324), (360, 658, 48, 324), (704, 998, 54, 324), (1044, 1341, 64, 324), (22, 316, 436, 707), (362, 654, 450, 697), (706, 998, 441, 701), (1046, 1338, 446, 711)]):
    out[i // 4 * 512:i // 4 * 512 + 512, i % 4 * 512:i % 4 * 512 + 512] = rs(g[y0 * 2:y1 * 2, x0 * 2:x1 * 2], 512, 512)
sv(out, 'garage', 84)
# --- Metall und Planen, 4 × 512 nebeneinander: Trapezblech 3 m, Zeltplane 6 m, Lkw-Wand 3 m, Paneele 5 m; Lichtverlauf herausgerechnet, kachelbar ---
m = ld('metall'); out = []
for (y0, y1, x0, x1), r, hell in [((20, 1000, 20, 1000), 200, 176), ((540, 1000, 1220, 1820), 160, 222), ((1090, 1960, 40, 1000), 220, 226), ((1272, 1792, 1118, 1958), 40, 205)]:
    c = m[y0:y1, x0:x1]; f = blurx(blurx(c.mean(-1), min(r, (x1 - x0) // 3), 1), min(r, (y1 - y0) // 3), 0)[..., None]; g = c.mean(-1, keepdims=True); c = (g * .8 + c * .2) / np.maximum(f, 1) * hell
    b = (y1 - y0) // 9; out.append(rs(wrap(wrap(c, b), b, 0), 512, 512))
sv(np.concatenate(out, 1), 'metall', 86)
# --- Hochhausfassaden, 4 × 1024 als 2048×2048: Glas, Betonraster, Loggien, Bronze ---
h = ld('hochhaus'); n = h.shape[0] // 2; sv(np.concatenate([np.concatenate([rs(h[a * n + 6:a * n + n - 6, b * n + 6:b * n + n - 6], 1024, 1024) for b in (0, 1)], 1) for a in (0, 1)]), 'turm', 84)
# --- Griffleder des Lenkrads (Wildleder ohne Noppen, aus dem Lenkradfoto), kachelbar ---
w = ld('lenkrad')[700:1000, 225:385].mean(-1, keepdims=True); f = blurx(blurx(w[..., 0], 25, 1), 25, 0)[..., None]; w = np.repeat(40 + np.clip(w / np.maximum(f, 1) - 1, -.22, .3) * 40, 3, 2)   # ohne Naht und Falten, neutral grau
w = np.concatenate([w, w[:, ::-1]], 1); w = w[:300, :300]; sv(rs(wrap(wrap(w, 60), 60, 0), 512, 512), 'stoffe', 88)
# --- Natur und Mauerwerk: 4x2 à 512: Wald von oben, Fels, Pflaster, Fels mit Macchia (Poly Haven aerial_rocks_02, CC0) | Kalksteinmauer (Poly Haven yellow_stone_wall, CC0), deren Normal Map, Meer, Waldrand frei ---
import os
def glatt2(c, k=1.0, r=90):   # Lichtverlauf heraus, kachelbar
    m = c.mean(-1); f = blurx(blurx(m, r, 1), r, 0); c = c * (1 + k * (m.mean() / np.maximum(f, 1) - 1))[..., None]; return rs(wrap(wrap(c, 110), 110, 0), 512, 512)
_ph = os.path.join(sys.argv[1], '..', 'ph'); pk = lambda n: np.asarray(Image.open(os.path.join(_ph, n + '.jpg')).convert('RGB').resize((512, 512), Image.LANCZOS)).astype(float)
nt = ld('natur'); wa, fe = nt[1040:2040, 8:1016], nt[8:1016, 1040:2040]; pf = nt[1200:2000, 1040:2040]; me = nt[8:1016, 8:1016]
sv(np.concatenate([np.concatenate([glatt2(wa), glatt2(fe, .8), glatt2(pf, .9), pk('aerial_rocks_02_diff')], 1), np.concatenate([pk('yellow_stone_wall_diff'), pk('yellow_stone_wall_nor_gl'), glatt2(me), np.zeros((512, 512, 3))], 1)]), 'natur', 86)
# --- Horizont: drei Streifen (Laubwald, Fichten, Ort) à 1360x160, Farbe + Maske ---
hz = np.asarray(Image.open(os.path.join(sys.argv[1], 'horizont.png')).convert('RGBA')).astype(float); F = []; Mk = []
for y0, y1 in [(146, 398), (574, 896), (1137, 1300)]:
    c = hz[y0:y1]; al = np.clip((c[..., 3:] - 60) / 160, 0, 1); rgb = c[..., :3]; inn = np.where(al > .9, rgb, 0).sum((0, 1)) / max(1, (al > .9).sum()); rgb = rgb * al + inn * (1 - al)   # heller Freistellrand weg
    z = np.concatenate([rgb, al * 255], -1); z = wrap(z, 200); h = round((y1 - y0) / 2); col = rs(z[..., :3], 1360, h); m = rs(np.repeat(z[..., 3:], 3, 2), 1360, h); lu = col.mean(-1, keepdims=True); col = lu + (col - lu) * 1.05
    P = np.zeros((192, 1360, 3)) + inn; Q = np.zeros((192, 1360, 3)); P[192 - h:] = col; Q[192 - h:] = m; F.append(P); Mk.append(Q)
sv(np.concatenate(F), 'horizont_farbe', 84); sv(np.concatenate(Mk), 'horizont_maske', 80)
# --- Hotelfassaden (2x2 à 512): Stuck mit Lisenen (6 Achsen x 3 Geschosse), Arkaden (5 Bögen), klassizistisch (4 Achsenpaare x 2 Geschosse), weiße Bänder mit Goldglas (5 Geschosse) ---
ht = ld('hotel')
def hf(x0, y0, x1, y1, bx=0, by=0): c = ht[2 * y0:2 * y1, 2 * x0:2 * x1]; m = c.mean(-1); f = blurx(blurx(m, 260, 1), 260, 0); return rs(c * (m.mean() / np.maximum(f, 1))[..., None], 512, 512)
sv(np.concatenate([np.concatenate([hf(12, 64, 498, 322), hf(513, 2, 1022, 511)], 1), np.concatenate([hf(10, 760, 498, 924), hf(560, 538, 1010, 888)], 1)]), 'hotel', 86)
