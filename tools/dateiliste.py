"""Prüfsummenliste für den dauerhaften Dateispeicher (sw.js) erneuern.

Aufruf aus dem Projektordner, vor jedem Hochladen:
    python tools/dateiliste.py            schreibt die Liste in sw.js
    python tools/dateiliste.py --pruefen  meldet nur, ob sie noch stimmt (Rückgabewert 1 = veraltet)

Der Service Worker lädt eine Datei nur dann neu, wenn sich ihre Prüfsumme geändert hat. Eine geänderte Datei ohne
neue Liste käme bei Spielern mit gespeichertem Stand nie an.
"""
import hashlib, os, re, subprocess, sys
ORDNER = ('textures/', 'sounds/', 'fahrer/', 'liveries/')
ENDUNG = ('.jpg', '.png', '.webp', '.bin', '.glb', '.json', '.wav', '.mp3', '.woff2', '.webmanifest')
EIGEN = ('max.mp3',)   # liegt im Musik-Speicher
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def summe(p):
    d = open(os.path.join(W, p), 'rb').read()
    if p.endswith(('.json', '.webmanifest')): d = d.replace(b'\r\n', b'\n')   # im Repository stehen Textdateien mit LF
    return hashlib.sha256(d).hexdigest()[:16]

def main():
    alle = subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files'], cwd=W, capture_output=True, text=True, encoding='utf-8', check=True).stdout.splitlines()
    D = [p for p in sorted(alle) if p.endswith(ENDUNG) and ('/' not in p or p.startswith(ORDNER)) and p not in EIGEN and os.path.exists(os.path.join(W, p))]
    neu = '/*LISTE*/{' + ','.join(f"'{p}':'{summe(p)}'" for p in D) + '}/*ENDE*/'
    q = os.path.join(W, 'sw.js'); s = open(q, encoding='utf-8', newline='').read()
    t, n = re.subn(r'/\*LISTE\*/.*?/\*ENDE\*/', lambda _: neu, s, flags=re.S); assert n == 1
    if '--pruefen' in sys.argv: print('Liste stimmt' if s == t else 'LISTE VERALTET: python tools/dateiliste.py'); sys.exit(s != t)
    open(q, 'w', encoding='utf-8', newline='').write(t); print(len(D), 'Dateien')
main()
