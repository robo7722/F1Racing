"""Nachtstrecken: findet Flächen, die heller sind als die beleuchtete Fahrbahn.
Aufruf: python3 tools/pruefen/nachthell.py <Ziel.jpg> <Bild.jpg> ...
Negativbeispiel des Nutzers (24.12.2026): helle National Gallery und Publikum in Singapur.
Rot = große Fläche heller als die Bahn (Fund), gelb = fast so hell. Echte Lichtquellen (Leuchtschilder,
LED-Banden, Fenster, Flutlicht) sind erlaubt und von Hand auszusortieren."""
import sys, os
from PIL import Image, ImageDraw
import numpy as np
ziel, bilder = sys.argv[1], sys.argv[2:]
Z = 32; raus = []
for b in bilder:
    im = Image.open(b).convert('RGB'); a = np.asarray(im.convert('L')).astype(float); h, w = a.shape
    bahn = np.median(a[int(h * .72):int(h * .9), int(w * .4):int(w * .6)])   # Fahrbahn vor dem Auto
    d = ImageDraw.Draw(im); rot = gelb = 0
    for y in range(0, h - Z + 1, Z):
        for x in range(0, w - Z + 1, Z):
            m = a[y:y + Z, x:x + Z]; v = np.median(m)
            if y > h * .62 and w * .15 < x < w * .85: continue   # Fahrbahn selbst
            if v > bahn * 1.1: d.rectangle([x, y, x + Z - 1, y + Z - 1], outline=(255, 0, 0), width=2); rot += 1
            elif v > bahn * .8: d.rectangle([x, y, x + Z - 1, y + Z - 1], outline=(255, 220, 0)); gelb += 1
    d.text((6, h - 16), f'{os.path.basename(b)}  Bahn {bahn:.0f}  rot {rot}  gelb {gelb}', fill=(255, 255, 0))
    print(f'{os.path.basename(b):52s} Bahn {bahn:4.0f}  rot {rot:3d}  gelb {gelb:3d}'); raus.append(im.resize((800, int(800 * h / w))))
sp = 2; H = raus[0].height; Bg = Image.new('RGB', (800 * sp, H * ((len(raus) + sp - 1) // sp)))
for i, r in enumerate(raus): Bg.paste(r, (800 * (i % sp), H * (i // sp)))
Bg.save(ziel, quality=88)
