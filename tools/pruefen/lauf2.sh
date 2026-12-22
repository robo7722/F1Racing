# lauf2.sh SKRIPT KEY PORT ... : mehrere Läufe nacheinander, Ergebnis in <key>.txt
S=C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad; R=$(cygpath $S); J=$1; P=$2; shift 2; for k in "$@"; do JS=$J timeout 2400 $R/run.sh neu $k $P 2>&1 | grep -E "RES|page_err|rror:" | grep -v Abort | cut -c1-2600 | sed "s/^/$k /"; done; echo FERTIG
