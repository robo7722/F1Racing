"""Zuschauer-Atlas: schneidet die Figuren aus zwei Greenscreen-Bögen (tools/texturen/leute/a.png, b.png) aus
und legt sie in ein Raster aus 9 Spalten. Zeilen 0/1 sitzend (Füße bis Kopf), 2/3 stehend. Füße stehen auf der
Unterkante der Zelle, alle Figuren im selben Maßstab. Ergebnis: textures/leute_farbe.jpg und leute_maske.jpg"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
CW, HS, HT = 144, 288, 392; W, H = CW * 9, 2 * HS + 2 * HT
farbe = np.zeros((H, W, 3)); maske = np.zeros((H, W))
def figuren(pfad):
    a = np.asarray(Image.open(pfad).convert('RGB')).astype(float) / 255; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    al = 1 - np.clip((g - np.maximum(r, b) - .06) / .5, 0, 1); al = np.clip((al - .25) / .6, 0, 1)
    c = a.copy(); c[..., 1] = np.minimum(g, np.maximum(r, b) * 1.02 + .01)   # grünen Schein nehmen
    lb, n = nd.label(al > .3); box = nd.find_objects(lb); gr = nd.sum(al > .3, lb, range(1, n + 1)); L = []
    for k in range(n):
        if gr[k] < 3000: continue
        L.append((box[k], k + 1))
    return c, al, lb, L
for q, pfad in enumerate(['tools/texturen/leute/a.png', 'tools/texturen/leute/b.png']):
    c, al, lb, L = figuren(pfad); print(pfad, len(L), 'Figuren')
    for steh in (0, 1):
        R = sorted([x for x in L if (x[0][0].start > 280) == bool(steh)], key=lambda x: x[0][1].start); assert len(R) == 9, len(R)
        z = HS * q if not steh else 2 * HS + HT * q; hc = HT if steh else HS
        for i, (b, k) in enumerate(R):
            m = nd.binary_dilation(lb[b] == k, iterations=2) * al[b]; h, w = m.shape; h0 = max(0, h - hc + 4); w0 = max(0, (w - CW + 4) // 2)
            m = m[h0:, w0:w0 + CW - 4]; cc = c[b][h0:, w0:w0 + CW - 4]; h, w = m.shape; y, x = z + hc - 2 - h, i * CW + (CW - w) // 2
            farbe[y:y + h, x:x + w] = cc; maske[y:y + h, x:x + w] = m; print(steh, q, i, w, h)
# Farbe unter der Maske weiterlaufen lassen
idx = nd.distance_transform_edt(maske < .9, return_distances=False, return_indices=True); farbe = farbe[idx[0], idx[1]]
Image.fromarray((farbe * 255).clip(0, 255).astype('uint8')).save('textures/leute_farbe.jpg', quality=90, subsampling=0)
Image.fromarray((maske * 255).astype('uint8')).save('textures/leute_maske.jpg', quality=88); print(W, H)
