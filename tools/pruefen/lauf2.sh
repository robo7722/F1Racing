# lauf2.sh SKRIPT PORT KEY ... : mehrere Läufe nacheinander; ein stiller Abbruch wird gemeldet und einmal wiederholt
S=C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad; R=$(cygpath $S); J=$1; P=$2; shift 2
for k in "$@"; do for v in 1 2; do O=$(JS=$J timeout 2400 $R/run.sh neu $k $P 2>&1); A=$(echo "$O" | grep -E "RES|page_err|rror:" | grep -v Abort | cut -c1-2600); if echo "$A" | grep -q "RES"; then echo "$A" | sed "s/^/$k /"; break; else echo "$k ABBRUCH (Versuch $v): $(echo "$O" | grep -v '"shot"' | tail -3 | cut -c1-400 | tr '\n' ' ')"; fi; done; done; echo FERTIG
