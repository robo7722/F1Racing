#!/usr/bin/env python3
"""Vorher/Nachher-Bilder nebeneinander (Entwurf zur Abnahme) und Pixelvergleich (Nachweis „Bild unverändert“).

    python3 tools/grafik/vergleich.py blatt aus.jpg  "Vorher=a.png" "Nachher=b.png" [--titel "…"] [--breite 1280] [--spalten 2]
        legt die Bilder mit Beschriftung zu einem Blatt zusammen (beliebig viele Paare "Beschriftung=Datei")
    python3 tools/grafik/vergleich.py diff a.png b.png [--schwelle 6] [--aus diff.png]
        Anteil der Pixel, die sich um mehr als <schwelle> (0–255, größter Kanal) unterscheiden, mittlere und größte Abweichung;
        Rückgabewert 0 = gleich große Bilder verglichen. --aus schreibt ein Bild der Abweichungen (verstärkt).
    python3 tools/grafik/vergleich.py ausschnitt aus.jpg x,y,b,h "Vorher=a.png" "Nachher=b.png" [--zoom 2]
        derselbe Ausschnitt aus mehreren Bildern, vergrößert nebeneinander (Details zeigen)
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageChops

def schrift(px):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        try: return ImageFont.truetype(f, px)
        except OSError: pass
    return ImageFont.load_default()

def opt(a, name, std):
    if '--' + name in a:
        i = a.index('--' + name); v = a[i + 1]; del a[i:i + 2]; return v
    return std

def beschriften(im, text, px=None):
    px = px or max(16, im.width // 42); d = ImageDraw.Draw(im, 'RGBA'); f = schrift(px)
    w = d.textlength(text, font=f); d.rectangle([0, 0, w + px * 1.2, px * 1.7], fill=(0, 0, 0, 170)); d.text((px * 0.6, px * 0.3), text, font=f, fill=(255, 255, 255, 255)); return im

def blatt(a):
    titel = opt(a, 'titel', ''); breite = int(opt(a, 'breite', 1280)); spalten = int(opt(a, 'spalten', 2)); aus = a[0]
    teile = []
    for p in a[1:]:
        name, datei = p.split('=', 1); im = Image.open(datei).convert('RGB'); im = im.resize((breite, round(im.height * breite / im.width)), Image.LANCZOS); teile.append(beschriften(im, name))
    zeilen = (len(teile) + spalten - 1) // spalten; h = max(t.height for t in teile); rand = 8; kopf = 54 if titel else 0
    b = Image.new('RGB', (spalten * breite + (spalten + 1) * rand, kopf + zeilen * h + (zeilen + 1) * rand), (18, 20, 24))
    if titel: ImageDraw.Draw(b).text((rand + 4, 12), titel, font=schrift(28), fill=(235, 238, 242))
    for k, t in enumerate(teile): b.paste(t, (rand + (k % spalten) * (breite + rand), kopf + rand + (k // spalten) * (h + rand)))
    b.save(aus, quality=90); print(aus, b.size)

def diff(a):
    schwelle = int(opt(a, 'schwelle', 6)); aus = opt(a, 'aus', '')
    x, y = Image.open(a[0]).convert('RGB'), Image.open(a[1]).convert('RGB')
    if x.size != y.size: print('UNGLEICHE GRÖSSE', x.size, y.size); sys.exit(2)
    d = ImageChops.difference(x, y); r, g, b = d.split(); m = ImageChops.lighter(ImageChops.lighter(r, g), b); h = m.histogram(); n = x.width * x.height
    ueber = sum(h[schwelle + 1:]); mittel = sum(i * c for i, c in enumerate(h)) / n; groesst = max(i for i, c in enumerate(h) if c)
    print(f'{ueber / n * 100:.3f} % der Pixel über Schwelle {schwelle} · mittlere Abweichung {mittel:.3f} · größte {groesst} (von 255)')
    if aus: m.point(lambda v: min(255, v * 8)).save(aus)

def ausschnitt(a):
    zoom = float(opt(a, 'zoom', 2)); aus = a[0]; x, y, w, h = map(int, a[1].split(',')); teile = []
    for p in a[2:]:
        name, datei = p.split('=', 1); im = Image.open(datei).convert('RGB').crop((x, y, x + w, y + h)); im = im.resize((round(w * zoom), round(h * zoom)), Image.LANCZOS); teile.append(beschriften(im, name, max(14, round(w * zoom) // 34)))
    rand = 6; b = Image.new('RGB', (sum(t.width for t in teile) + rand * (len(teile) + 1), teile[0].height + 2 * rand), (18, 20, 24)); px = rand
    for t in teile: b.paste(t, (px, rand)); px += t.width + rand
    b.save(aus, quality=90); print(aus, b.size)

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('blatt', 'diff', 'ausschnitt'): print(__doc__); sys.exit(1)
    {'blatt': blatt, 'diff': diff, 'ausschnitt': ausschnitt}[a[0]](a[1:])
