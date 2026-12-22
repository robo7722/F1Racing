#!/bin/bash
# Spielläufe im Testbrowser begrenzen: höchstens 2 gleichzeitig (Software-Grafik belegt je Lauf ~2 Kerne; mehr Läufe auf einmal
# werden so langsam, dass Zeitlimits reißen). Aufruf:  tools/grafik/lauf.sh node tools/grafik/aufnahme.js Monza dry bilder 300,0 --mess
# Wartet, bis einer der Plätze frei ist, und führt dann den Befehl aus. Platzzahl mit F1_LAUF_PLAETZE änderbar.
N=${F1_LAUF_PLAETZE:-2}; D=${TMPDIR:-/tmp}/f1-lauf-plaetze; mkdir -p "$D"
while true; do
  for i in $(seq 1 "$N"); do
    exec 9>"$D/platz$i.lock"
    if flock -n 9; then "$@"; exit $?; fi
    exec 9>&-
  done
  sleep 3
done
