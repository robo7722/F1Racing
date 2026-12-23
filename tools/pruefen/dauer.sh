#!/bin/bash
# Dauerbetrieb für die Cloud: Strecke einmal bauen (rund 45 s) und offen lassen, danach beliebig viele Bilder/Messungen.
#   bash tools/pruefen/dauer.sh auf bcn 9300        Strecke öffnen (im Hintergrund starten), Protokoll qc-reports/dauer/bcn/log.txt
#   bash tools/pruefen/dauer.sh js  bcn datei.js     Skript in der offenen Strecke ausführen, wartet auf das Ergebnis; shot(name) legt Bilder nach qc-reports/dauer/bcn/
#   bash tools/pruefen/dauer.sh zu  bcn              beenden (räumt Browser und Profil ab)
# Nach jeder Änderung an index.html: zu, dann wieder auf. Höchstens zwei Strecken gleichzeitig.
W=$(cd "$(dirname "$0")/../.." && pwd); O="$W/qc-reports/dauer/$2"; B="$O/auftrag"; mkdir -p "$B"
case "$1" in
  auf) rm -f "$B"/*; F1ROOT="${F1ROOT:-$W}" python3 "$W/tools/pruefen/probe.py" "$2" --port "$3" ${X:-} --out "$O" --bleib "$B" --timeout 900 > "$O/log.txt" 2>&1; tail -3 "$O/log.txt";;
  js) n=$(date +%s%N); cp "$3" "$B/$n.neu"; mv "$B/$n.neu" "$B/$n.js"; for i in $(seq 1 1100); do [ -f "$B/$n.txt" ] && { cat "$B/$n.txt"; rm "$B/$n.txt"; exit 0; }; sleep .5; done; echo "keine Antwort"; exit 1;;
  zu) touch "$B/ende";;
esac
