"""Prüfbilder je Streckenabschnitt: links echtes Luftbild (nur Fahrbahnrand, Metermarken alle 50 m, L/R = Seite in Fahrtrichtung),
rechts dasselbe mit dem Ergebnis (blau Asphalt-Auslauf, gelb Kies, grün neue Absperrung).
    python tools/auslauf/pruefbilder.py SPIEL_ORDNER ziel_ordner schlüssel … [--laenge 400]"""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import luftbild, profil

def bilder(dirg, out, k, seg=400.0):
    E, P = profil.profil(dirg, k)
    nw = profil.neu_wande(E, P); fl = profil.flaechen(E, P)
    os.makedirs(out, exist_ok=True); L = E['L']; liste = []
    s0 = 0.0
    while s0 < L - 20:
        s1 = min(L, s0 + seg + 40)
        a = luftbild.overlay(E, k, 18, s0, s1, None, None, None, nur_rand=True, marken=50)
        b = luftbild.overlay(E, k, 18, s0, s1, nw, None, fl, alt=False, marken=50)
        c = Image.new('RGB', (a.width * 2 + 12, a.height), 'white'); c.paste(a, (0, 0)); c.paste(b, (a.width + 12, 0))
        c.thumbnail((2000, 2000))
        f = os.path.join(out, f'{k}_{int(s0):05d}.jpg'); c.save(f, quality=84); liste.append({'datei': f, 'von': s0, 'bis': s1})
        s0 += seg
    return liste

if __name__ == '__main__':
    a = sys.argv; seg = float(a[a.index('--laenge') + 1]) if '--laenge' in a else 400.0
    idx = {}
    for k in [x for x in a[3:] if not x.startswith('--') and x != str(seg) and not x.replace('.', '').isdigit()]:
        idx[k] = bilder(a[1], a[2], k, seg); print(k, len(idx[k]), 'Bilder', flush=True)
    json.dump(idx, open(os.path.join(a[2], 'index.json'), 'w'), indent=1)
