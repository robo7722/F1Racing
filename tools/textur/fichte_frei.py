# Fichtenzweig im Baum-Atlas freistellen: helle, farblose Lücken zwischen den Nadeln aus der Maske nehmen,
# darunter Nadelfarbe auffüllen (sonst weiße Säume an nahen Fichten). Aufruf: python tools/textur/fichte_frei.py
import numpy as np
from PIL import Image
from scipy import ndimage as nd
F, M = 'textures/baum_farbe.jpg', 'textures/baum_maske.jpg'
f = np.asarray(Image.open(F).convert('RGB')).astype(float); m = np.asarray(Image.open(M).convert('RGB')).astype(float).copy(); f = f.copy()
c = f[1024:, :1000]; k = m[1024:, :1000, 0]
hell, bunt = c.max(2), c.max(2) - c.min(2)
weich = nd.gaussian_filter(c, (1.2, 1.2, 0)); h2, b2 = weich.max(2), weich.max(2) - weich.min(2)
schleier = np.clip((h2 - 96) / 34, 0, 1) * np.clip((44 - b2) / 16, 0, 1)      # hell und fast grau = Hintergrund
neu = np.minimum(k, 255 * (1 - schleier))
gut = (neu > 215) & (hell < 135) & (nd.maximum_filter(schleier, 5) < .1)
i = nd.distance_transform_edt(~gut, return_distances=False, return_indices=True); voll = c[i[0], i[1]]
glatt = nd.gaussian_filter(voll, (3, 3, 0)); w = np.clip(nd.gaussian_filter((~gut).astype(float), 1), 0, 1)[..., None]
f[1024:, :1000] = c * (1 - w) + (voll * .5 + glatt * .5) * w
m[1024:, :1000] = neu[..., None]
Image.fromarray(f.clip(0, 255).astype('uint8')).save(F, quality=90, subsampling=0); Image.fromarray(m.clip(0, 255).astype('uint8')).save(M, quality=90)
print('Maske Zweig vorher/nachher', round(k.mean(), 1), round(neu.mean(), 1))
