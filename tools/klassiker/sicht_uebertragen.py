"""Überträgt die Sichtbarkeitsliste der Klassiker-Fahrer (modelle/klassiker/fahrer_sicht.json) auf eine neue f1fahrer.bin, deren Hände neu gebaut wurden:
gleiche Dreiecke (an den Eckpunkten erkannt) behalten ihr Kennzeichen, neue gelten als sichtbar. Ohne passende Anzahl nutzt das Spiel das volle Netz.
Aufruf: python tools/klassiker/sicht_uebertragen.py ALTE_f1fahrer.bin [f1fahrer.bin]   (die alte Datei ist die, für die gemessen wurde)"""
import sys, os, json, base64, numpy as np
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(W, 'tools', 'lenkrad'))
from check_lenkrad import load_bin
def ecken(p): P, _, _, _, F = load_bin(p); return [tuple(np.round(t, 5).ravel() + 0.0) for t in P[F]]
A = ecken(sys.argv[1]); N = ecken(sys.argv[2] if len(sys.argv) > 2 else os.path.join(W, 'f1fahrer.bin')); alt = {t: i for i, t in enumerate(A)}; j = [alt.get(t, -1) for t in N]
Z = os.path.join(W, 'modelle', 'klassiker', 'fahrer_sicht.json'); J = json.load(open(Z, encoding='utf8'))
for k, v in J.items():
    if v['n'] != len(A): sys.exit(f"{k}: Liste gilt für {v['n']} Dreiecke, alte Datei hat {len(A)}")
    b = np.unpackbits(np.frombuffer(base64.b64decode(v['vis']), np.uint8), bitorder='little'); n = np.array([b[i] if i >= 0 else 1 for i in j], np.uint8)
    v.update(n=len(N), sichtbar=int(n.sum()), vis=base64.b64encode(np.packbits(n, bitorder='little').tobytes()).decode())
open(Z, 'w', encoding='utf8', newline='').write(json.dumps(J, separators=(',', ':'))); print('übertragen:', sum(i >= 0 for i in j), 'von', len(N))
