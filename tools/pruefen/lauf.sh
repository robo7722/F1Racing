#!/bin/bash
# Prüflauf für Windows (Git Bash) und Linux/Cloud:
#   V="window.__W='heavy';" JS=nan.js bash tools/pruefen/lauf.sh rbr 9200
# JS = Skript aus tools/pruefen, V = Vorgaben davor, Strecke, freier Port (der nächste Port wird mitbenutzt).
# Bilder: qc-reports/lauf/<strecke>/ (nicht im Repository). Höchstens zwei Läufe gleichzeitig, in der Cloud (Software-Zeichner) nur einer.
D=$(cd "$(dirname "$0")" && pwd); W=$(cd "$D/../.." && pwd); command -v cygpath >/dev/null && { D=$(cygpath -m "$D"); W=$(cygpath -m "$W"); }
export F1ROOT="$W"; O="$W/qc-reports/lauf/$1"; mkdir -p "$O"; F="$O/_skript_$2.js"
{ echo "window.__K='$1'; ${V:-}"; cat "$D/${JS:-leer.js}"; } > "$F"
PY=$(command -v python3 || true); case "$(uname -s)" in MINGW*|MSYS*) PY=python;; esac
"$PY" "$D/probe.py" "$1" --port "$2" ${X:-} --script "$F" --out "$O" --timeout "${T:-400}"; E=$?; rm -f "$F"; exit $E
