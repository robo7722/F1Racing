#!/bin/bash
# run.sh <alt|neu|wzA|wzB|wzC> key port   (höchstens 2 Spiel-Läufe gleichzeitig, wartet sonst)
SP=/c/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad
B="C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots"
case "$1" in alt) export F1ROOT="$B/gischt";; neu) export F1ROOT="$B/grafik";; *) export F1ROOT="$B/$1";; esac
mkdir -p $SP/warte; TK=$SP/warte/$(date +%s%N)_$$; [ "$1" = neu ] && TK=$SP/warte/0$(date +%s%N)_$$; : > $TK; trap 'rm -f $TK' EXIT
L=""; while [ -z "$L" ]; do touch $TK; find $SP/warte -type f -mmin +1 -delete 2>/dev/null; if [ "$(ls $SP/warte | head -1)" = "$(basename $TK)" ]; then for i in 1 2; do find $SP/slot$i -maxdepth 0 -mmin +4 -exec rmdir {} \; 2>/dev/null; if mkdir $SP/slot$i 2>/dev/null; then L=$SP/slot$i; break; fi; done; fi; [ -z "$L" ] && sleep 1; done; rm -f $TK
P=$3; ab() { [ -n "$KP" ] && kill $KP 2>/dev/null; powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$(cygpath -w $SP)\\aufraeumen.ps1" $P >/dev/null 2>&1; rmdir $L 2>/dev/null; exit 1; }; trap ab TERM INT; trap 'rmdir $L 2>/dev/null' EXIT
mkdir -p $SP/$1/$2
{ echo "window.__K='$2'; ${V:-}"; cat $SP/${JS:-a.js}; } > $SP/s_$1_$2_$3.js
python $SP/probe.py $2 --port $3 ${X:-} --script "$(cygpath -m $SP)/s_$1_$2_$3.js" --out "$(cygpath -m $SP)/$1/$2" --timeout 400 > $SP/log_$1_$2_$3.txt 2>&1 &
KP=$!; wait $KP; cut -c1-6000 $SP/log_$1_$2_$3.txt; rm -f $SP/log_$1_$2_$3.txt; powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$(cygpath -w $SP)\\aufraeumen.ps1" $P >/dev/null 2>&1   # erst aufräumen, dann den Platz freigeben (im Hintergrund traf es den nächsten Lauf am selben Port)
