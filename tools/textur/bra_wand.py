#!/usr/bin/env python3
"""Wandbild von Interlagos: sechs Streifen (4:1, je 33 m lang) aus zwei erzeugten Bildern zu textures/wz_bra_wand.jpg.
Reihen von oben nach unten = entlang der Wand von links nach rechts; die Enden laufen über 40 Bildpunkte ineinander.
Aufruf: python tools/textur/bra_wand.py <bild_a> <bild_b> textures/wz_bra_wand.jpg"""
import sys
import numpy as np
from PIL import Image, ImageFilter

W, H, U = 2048, 341, 44
SCHNITT = [[(2, 254), (258, 510), (514, 766)], [(2, 250), (255, 505), (510, 766)]]
teile = []
for datei, sch in zip(sys.argv[1:3], SCHNITT):
    im = Image.open(datei).convert('RGB')
    for y0, y1 in sch:
        s = im.crop((0, y0, im.width, y1)).resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
        teile.append(np.asarray(s).astype(float))
# Nahtstellen: jede Seite zieht zur Mitte hin auf das Mittel beider Randspalten, am Stoß sind beide gleich
for k in range(5):
    a, b = teile[k].copy(), teile[k + 1].copy()
    t = np.arange(U)[None, :, None] / U
    w = .5 * (1 - t) ** 1.5          # Anteil der gespiegelten Nachbarspalten: am Stoß 50 %, nach U Bildpunkten 0
    teile[k][:, W - U:][:, ::-1] = a[:, W - U:][:, ::-1] * (1 - w) + b[:, :U] * w
    teile[k + 1][:, :U] = b[:, :U] * (1 - w) + a[:, W - U:][:, ::-1] * w
aus = np.zeros((2048, W, 3)); 
for k, s in enumerate(teile): aus[k * H:(k + 1) * H] = s
aus[6 * H:] = teile[5][-1:]
Image.fromarray(aus.clip(0, 255).astype('uint8')).save(sys.argv[3], quality=84, optimize=True)
