"""Erzeugte Auslaufdaten (profil.py --js) in index.html zwischen /*@auslauf:data{*/ und /*}@auslauf:data*/ eintragen.
    python tools/auslauf/einbauen.py daten.js"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
a, b = '/*@auslauf:data{*/\n', '/*}@auslauf:data*/'
i, j = s.index(a) + len(a), s.index(b)
s = s[:i] + open(sys.argv[1], encoding='utf-8').read() + s[j:]
open(p, 'w', encoding='utf-8').write(s)
print('eingetragen:', open(sys.argv[1], encoding='utf-8').read().count('AUSLAUF.'), 'Strecken')
