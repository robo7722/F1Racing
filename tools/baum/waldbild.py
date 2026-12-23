"""Ferne Bäume als Fotos: zwei Bögen (4x2 Bäume auf Magenta, ElevenLabs) -> textures/wz_wald_<name>.jpg.
Zeilen des Ergebnisses: Nadel Farbe, Nadel Maske, Laub Farbe, Laub Maske; je 8 Felder 256x448, Baum steht unten auf, füllt die Höhe.
Aufruf: python tools/baum/waldbild.py nadel.png laub.png textures/wz_wald_alpen.jpg"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
CW, CH = 256, 448
def bogen(p):
    a = np.asarray(Image.open(p).convert('RGB')).astype(float) / 255; H, W = a.shape[:2]
    F = np.zeros((CH, CW * 8, 3)); M = np.zeros((CH, CW * 8))
    bg = np.median(a[:12].reshape(-1, 3), 0); print(p, 'Hintergrund', bg.round(2))
    # Deckung aus dem Magenta-Überschuss: min(R, B) - G, am Hintergrund = 1
    ub = lambda q: np.minimum(q[..., 0], q[..., 2]) - q[..., 1]
    al = 1 - np.clip((ub(a) - .03) / (ub(bg[None])[0] - .1), 0, 1)
    c = np.where(al[..., None] > .25, (a - bg * (1 - al[..., None])) / np.maximum(al[..., None], .25), 0).clip(0, 1)
    d = np.minimum(np.minimum(c[..., 0], c[..., 2]) - c[..., 1], 1); c[..., 0] -= np.maximum(d, 0); c[..., 2] -= np.maximum(d, 0)
    c[..., 0] = np.minimum(c[..., 0], c[..., 1] * .97); c[..., 2] = np.minimum(c[..., 2], c[..., 1] * .82)   # Magenta-Reste in halbdeckenden Zweigen: sonst Rotstich im Wald
    lab, n = nd.label(nd.binary_dilation(al > .5, iterations=4)); gr = nd.sum(al > .5, lab, range(1, n + 1)); top = np.argsort(gr)[::-1][:8] + 1
    box = [(nd.center_of_mass(lab == i), i) for i in top]; box.sort(key=lambda q: (q[0][0] > H / 2, q[0][1]))
    for k, (_, i) in enumerate(box):
        m = al * (lab == i); ys, xs = np.where(m > .5); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        s = min((CH - 6) / (y1 - y0), (CW - 12) / (x1 - x0)); w, h = round((x1 - x0) * s), round((y1 - y0) * s)
        ma = m[y0:y1, x0:x1]; co = c[y0:y1, x0:x1] * ma[..., None]
        r = lambda q: np.asarray(Image.fromarray(q.astype(np.float32)).resize((w, h), Image.LANCZOS))
        mm = r(ma).clip(0, 1); cc = np.stack([r(co[..., j]) for j in range(3)], -1) / np.maximum(mm, .05)[..., None]
        X = k * CW + (CW - w) // 2; Y = CH - h; M[Y:, X:X + w] = mm; F[Y:, X:X + w] = np.where(mm[..., None] > .3, cc, 0)
        print('  Baum', k, 'Breite/Höhe', round(w / h, 2), 'Feld', w, h)
        # Farbe über den Rand hinausziehen (sonst Säume in den Mip-Stufen)
        f = F[:, k * CW:(k + 1) * CW]; g = M[:, k * CW:(k + 1) * CW] > .75
        ix = nd.distance_transform_edt(~g, return_distances=False, return_indices=True); w1 = nd.gaussian_filter(np.where(g[..., None], f, 0), (9, 9, 0)) / np.maximum(nd.gaussian_filter(g.astype(float), 9), 1e-3)[..., None]
        mit = f[g].mean(0); dist = nd.distance_transform_edt(~g)[..., None]; near = f[ix[0], ix[1]]
        t = np.clip(dist / 14, 0, 1); f[:] = np.where(g[..., None], f, near * (1 - t) + mit * t)
    return F, M
def main():
    R = []
    for p in sys.argv[1:3]:
        F, M = bogen(p); R += [F, np.repeat(M[..., None], 3, 2)]
    o = (np.concatenate(R).clip(0, 1) * 255).astype(np.uint8); Image.fromarray(o).save(sys.argv[3], quality=88, optimize=True); print(o.shape)
main()
