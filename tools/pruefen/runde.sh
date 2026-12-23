#!/bin/bash
# runde.sh <strecke> <name> "s,lat,h,s2,lat2,h2;..." : Bilder in einer offenen Strecke (dauer.sh) aufnehmen und zu einem Blatt legen (Spalten: SP, Standard 2)
#   runde.sh bcn runde alle 12   -> 12 gleichmäßig verteilte Fahrerblicke
W=$(cd "$(dirname "$0")/../.." && pwd); F=$(mktemp --suffix=.js)
if [ "$3" = alle ]; then V="(L=>Array.from({length:$4},(_,i)=>[L*(i+${5:-0})/$4,0,1.6,L*(i+${5:-0})/$4+45,0,1.2]))(window.__dbg().L)"; else V="[$(echo "$3" | sed 's/;/],[/g; s/^/[/; s/$/]/')]"; fi
echo "let n=0; const V=$V; for (const v of V) { window.__view(...v); await shot('$2_'+(n++)); } return JSON.stringify(V.map(v=>Math.round(v[0])));" > "$F"
bash "$W/tools/pruefen/dauer.sh" js "$1" "$F"; rm "$F"
python3 - "$W/qc-reports/dauer/$1" "$2" "${SP:-2}" <<'P'
import sys,glob,os
from PIL import Image,ImageDraw
o,n,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=sorted(glob.glob(f'{o}/{n}_[0-9]*.jpg'),key=lambda p:int(p.rsplit('_',1)[1][:-4])); I=[Image.open(p) for p in f]; w,h=I[0].size; s=min(1,1900/c/w); w,h=int(w*s),int(h*s)
B=Image.new('RGB',(c*w,-(-len(I)//c)*h))
for i,a in enumerate(I): B.paste(a.resize((w,h)),(i%c*w,i//c*h)); ImageDraw.Draw(B).text((i%c*w+6,i//c*h+4),os.path.basename(f[i]),fill='yellow')
B.save(f'{o}/blatt_{n}.jpg',quality=88); print(f'{o}/blatt_{n}.jpg',B.size)
P
