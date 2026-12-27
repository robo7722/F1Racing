#!/usr/bin/env python3
"""Grafik-Trailer (rund 59 s) schneiden: je Einstellung erst „Vorher“, dann schiebt eine schräge Kante das „Nachher“ darüber.
   Aufruf: python3 tools/trailer/schnitt_grafik.py <Musik.mp3> <Ausgabe.mp4> [--aus trailer-ausgabe]
   Vorher: node tools/trailer/schrift_grafik.js <aus>/schrift_grafik. Das Ergebnis enthält geschützte Musik – nicht ins Repository."""
import sys, os, subprocess, numpy as np
from PIL import Image
a = sys.argv[1:]; AUS = a[a.index('--aus') + 1] if '--aus' in a else 'trailer-ausgabe'; musik, ziel = a[0], a[1]
FPS, W, H, BH, TAKT, MUSIK_AB = 30, 1920, 1080, 804, 2.182, 28.31; OBEN = (H - BH) // 2
# Szene, Ortsschild, Takte, Beginn der Überblendung (s), Haltezeit bei geteiltem Bild (s)
PLAN = [('g1_yas', 'yas', 4.0, 1.9, 0.4), ('i1_monaco', 'monaco', 3.0, 1.6, 0.4), ('i2_strip', 'vegas', 3.0, 1.6, 0.4),
        ('i4_mbs', 'mbs', 3.0, 1.6, 0.4), ('h4_spa', 'spa', 3.0, 1.6, 0.4), ('i5_miami', 'miami', 2.0, 1.0, 0.2),
        ('i6_cot', 'cot', 2.5, 1.4, 0.3), ('w3_bak', 'bak', 2.0, 1.0, 0.2), ('i8_rbr', 'rbr', 3.0, 1.6, 0.4)]
SCHLUSS = 3.2   # Schlusstafel (s)
DAUER = round(sum(p[2] for p in PLAN) * TAKT * FPS) / FPS + SCHLUSS; GESAMT = round(DAUER * FPS)
FAHRT, SCHRAEG, BREITE = 0.8, 150, 7
def lade(p): return np.asarray(Image.open(p).convert('RGB'), np.float32)
def schild(n):
    im = np.asarray(Image.open(os.path.join(AUS, 'schrift_grafik', n + '.png')).convert('RGBA'), np.float32); return im[..., :3], im[..., 3:] / 255
S = {n: schild(n) for n in ['vorher', 'nachher'] + ['ort_' + p[1] for p in PLAN] + ['erk_yas']}
def drauf(bild, n, k=1.0, maske=None):
    rgb, al = S[n]; al = al * k
    if maske is not None: al = al * maske
    bild += (rgb - bild) * al
weich = lambda u: u * u * (3 - 2 * u)
X = np.arange(W, dtype=np.float32)[None, :] + (np.arange(BH, dtype=np.float32)[:, None] / BH - 0.5) * SCHRAEG   # schräge Kante
def kante(t, w, halt):
    """Lage der Kante in Pixeln: links von ihr ist schon das neue Bild."""
    a, e = -SCHRAEG, W + SCHRAEG; m = W / 2
    if t < w: return None
    if t < w + FAHRT: return a + (m - a) * weich((t - w) / FAHRT)
    if t < w + FAHRT + halt: return m + 30 * (t - w - FAHRT)
    u = min(1, (t - w - FAHRT - halt) / FAHRT); s = m + 30 * halt; return s + (e - s) * weich(u)
HELLER = {'i4_mbs': 0.82}
def bild_von(art, sz, i):
    d = os.path.join(AUS, art, 'bilder', sz); p = os.path.join(d, '%04d.jpg' % (i + 1))
    if not os.path.exists(p): sys.exit('Bild fehlt: ' + p)
    b = lade(p)
    if sz in HELLER: b = 255 * (b / 255) ** HELLER[sz]   # Nachtbild leicht aufgehellt, in beiden Fassungen gleich
    return b
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-ss', str(MUSIK_AB), '-t', str(DAUER), '-i', musik, '-af', f'afade=t=in:d=0.15,afade=t=out:st={DAUER - 1.7}:d=1.7', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DAUER), ziel], stdin=subprocess.PIPE)
rng = np.random.default_rng(3); geschrieben = 0; takt = 0.0
def schreibe(innen, voll=None):
    global geschrieben
    if voll is None:
        voll = np.zeros((H, W, 3), np.float32); voll[OBEN:OBEN + BH] = innen + rng.normal(0, 1.4, (BH, W, 1))
    ff.stdin.write(np.clip(voll, 0, 255).astype(np.uint8).tobytes()); geschrieben += 1
for sz, ort, takte, w, halt in PLAN:
    anfang = geschrieben; takt += takte; n = round(takt * TAKT * FPS) - anfang
    for k in range(n):
        t = k / FPS; i = k
        x = kante(t, w, halt)
        ende = w + 2 * FAHRT + halt
        if x is None: b = bild_von('alt', sz, i).copy(); drauf(b, 'vorher')
        elif t >= ende: b = bild_von('neu', sz, i).copy(); drauf(b, 'nachher', max(0, min(1, (n / FPS - t) / 0.2)))
        else:
            alt, neu = bild_von('alt', sz, i).copy(), bild_von('neu', sz, i).copy(); m = np.clip((x - X) + 0.5, 0, 1)[..., None]
            drauf(alt, 'vorher'); drauf(neu, 'nachher'); b = alt + (neu - alt) * m
            d = np.abs(X - x)[..., None]; b += (np.array([255, 255, 255], np.float32) - b) * np.clip(BREITE / 2 - d + 0.5, 0, 1); b += np.array([225, 6, 0], np.float32) * np.exp(-d / 18) * 0.5
        drauf(b, 'ort_' + ort, max(0, min(1, (t - 0.1) / 0.25, (n / FPS - t) / 0.2)))
        if sz == 'g1_yas': drauf(b, 'erk_yas', max(0, min(1, (t - ende - 0.2) / 0.35, (n / FPS - t) / 0.25)))
        if anfang == 0 and t < 0.3: b *= t / 0.3
        elif anfang and k < 3: b += (255 - b) * (0.35 - 0.11 * k)   # kurzer Lichtblitz auf dem Schnitt
        schreibe(b)
titel = lade(os.path.join(AUS, 'schrift_grafik', 'titel.png')); n = GESAMT - geschrieben
for k in range(n):
    t = k / FPS; z = 1 + 0.025 * t
    im = Image.fromarray(titel.astype(np.uint8)).resize((round(W * z), round(H * z)), Image.BICUBIC); x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    schreibe(None, np.asarray(im.crop((x0, y0, x0 + W, y0 + H)), np.float32) * min(1, t / 0.25, max(0, (n / FPS - t) / 0.7)))
ff.stdin.close(); ff.wait(); print(ziel, geschrieben, 'Bilder', round(os.path.getsize(ziel) / 1e6, 1), 'MB')
