#!/usr/bin/env python3
"""Innenwand des Cockpits je Auto als kleine Tabelle (freie halbe Breite), an die sich Ärmel und Stulpe im Shader anlegen.
python3 hand_wand.py daten.json …  (Ausgabe von hand_wand.js) → Zeile je Auto: Kennung und Tabelle (base64), Raster wie WAND_R in index.html."""
import json, sys, base64, numpy as np
from scipy.ndimage import minimum_filter, maximum_filter
Y0, Z0, DY, DZ, NY, NZ, IN, MAX = .30, .08, .02, .04, 22, 18, .15, .32   # Reihen: Höhe, Spalten: Länge; IN: ab hier zählt eine Fläche als Wand
F = 4   # Feinraster je Feld
def tab(M, sg):
    ys, zs = Y0 + DY * (np.arange(NY * F) / F), Z0 + DZ * (np.arange(NZ * F) / F); W = np.full((NY * F, NZ * F), MAX)
    for m in M:
        for (a, b, c) in np.array(m['T']).reshape(-1, 3, 3):
            p = np.stack([a, b, c]); d = (b[1]-a[1])*(c[2]-a[2]) - (b[2]-a[2])*(c[1]-a[1])
            if abs(d) < 1e-9: continue
            i0, i1 = np.searchsorted(ys, [p[:,1].min(), p[:,1].max()]); k0, k1 = np.searchsorted(zs, [p[:,2].min(), p[:,2].max()])
            if i0 == i1 or k0 == k1: continue
            Y, Z = np.meshgrid(ys[i0:i1], zs[k0:k1], indexing='ij')
            u = ((Y-a[1])*(c[2]-a[2]) - (Z-a[2])*(c[1]-a[1])) / d; v = ((b[1]-a[1])*(Z-a[2]) - (b[2]-a[2])*(Y-a[1])) / d
            x = sg * (a[0] + u*(b[0]-a[0]) + v*(c[0]-a[0])); ok = (u >= 0) & (v >= 0) & (u+v <= 1) & (x > IN)
            w = W[i0:i1, k0:k1]; w[ok] = np.minimum(w[ok], x[ok])
    return W
if __name__ == '__main__':
    for f in sys.argv[1:]:
        for R in json.JSONDecoder().raw_decode(open(f).read())[0]:
            o = []
            for sg in (1, -1):
                W = tab(R['M'], sg); W = minimum_filter(maximum_filter(W, size=(1, 7)), size=(1, 7))   # Schalthebel und andere schmale Teile sind keine Wand
                W = minimum_filter(W, size=(2*F+1, 2*F+1))[::F, ::F]; o.append(W)
                print(R['d'], 'x>0' if sg > 0 else 'x<0', file=sys.stderr); print('\n'.join(f"{Y0+DY*i:.2f} " + ' '.join('  .' if v >= MAX else f'{v*1000:3.0f}' for v in W[i, ::2]) for i in range(NY-1, -1, -2)), file=sys.stderr)
            print(R['d'], base64.b64encode(np.round(np.stack(o) / MAX * 255).astype(np.uint8).tobytes()).decode())
