# Baut klippf.js (Neubau mit REBUILD, für pruefe.py) und klippd.js (für die offene Strecke in dauer.sh, ohne Neubau) aus qc/klipp.js.
# Nach jeder Änderung an qc/klipp.js laufen lassen, sonst prüft klippf.js mit einem alten Stand.
import json, pathlib
W = pathlib.Path(__file__).resolve().parents[2]; O = W / 'tools/pruefen'
t = json.dumps('(() => { ' + (W / 'qc/klipp.js').read_text(encoding='utf-8') + '\n return klippPruefung({ max: 400 }); })()')
kopf = (O / 'klippf.js').read_text(encoding='utf-8').split('\n')[0]
(O / 'klippf.js').write_text(kopf + '\nreturn JSON.stringify(ev(' + t + '));\n', encoding='utf-8')
(O / 'klippd.js').write_text('const ev = window.__stkEval;\nreturn JSON.stringify(ev(' + t + '));\n', encoding='utf-8')
