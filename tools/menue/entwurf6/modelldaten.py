# python3 modelldaten.py <strecke> <res.json>: Export aus dem Spiel und Hausumrisse zu d_<strecke>.js
import json, sys, re
k, q = sys.argv[1:3]; d = json.load(open(q)); d['B'] = []
if k == 'mc':
    d['B'] = json.load(open('h_mc.json'))
open(f'd_{k}.js', 'w').write('window.D=' + json.dumps(d, separators=(',', ':')))
