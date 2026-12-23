# Tabelle docs/LEISTUNG-VERGLEICH.md aus wzD_perf/*.json
import json,os,statistics as st
N=dict(spa='Spa',rbr='Spielberg',bcn='Barcelona',hun='Ungarn',zan='Zandvoort',monza='Monza',nos='Nordschleife',sil='Silverstone',mc='Monaco',vegas='Las Vegas',sgp='Singapur',baku='Baku',mel='Melbourne',chn='Shanghai',suz='Suzuka',bhr='Bahrain',jed='Jeddah',mia='Miami',mtl='Montréal',mad='Madrid',cota='Austin',mex='Mexiko',bra='Interlagos',qat='Katar',yas='Abu Dhabi')
def l(a,k,q):
    try: return json.load(open(f'wzD_perf/{a}_{k}_{q}.json'))[q]
    except Exception: return None
z=lambda v:f'{v:,.0f}'.replace(',','.')
p=lambda a,b:f'{(b/a-1)*100:+.0f} %'
rd=lambda f:open(f).read().strip()
m=lambda L,f:st.mean(v[f] for v in L)
NAME={'I2352:ffffff':'Reifenstapel (784 Dreiecke je Stück)','I3504:ffffff':'Reifenstapel','I528:ffffff':'geparkte Autos (176 je Stück)','M17710:ffffff':'fernes Gelände','M3721:d8cba2:Bild':'Geländekacheln','M12930:d8cba2:Bild':'Geländekacheln nah','M2601:ffffff:Bild':'Geländekacheln','M2601:e6e2c0:Bild':'Geländekacheln','I24:8d959c':'Zaunpfosten'}
nm=lambda q:NAME.get(q,'Netz '+q)
out=[];U=[];ges={}
for q,t in(('high','Grafik hoch'),('low','Grafik niedrig')):
    ziel=15 if q=='high' else 0
    out+=['',f'## {t}','',f'Ziel: Dreiecke höchstens {ziel} % über alt.' if ziel else 'Ziel: Dreiecke möglichst nicht über alt.','','| Strecke | Dreiecke alt | vorher | jetzt | jetzt zu alt | Aufrufe alt | jetzt | | Texturen alt | jetzt | | Bildzeit alt ms | jetzt ms |','|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for k,n in N.items():
        A,B,V=l('alt',k,q),l('neu',k,q),l('vorher/neu',k,q)
        if not A or not B:
            out.append('| '+' | '.join([n,z(m(A,'t')) if A else 'offen',z(m(V,'t')) if V else '–','offen',(p(m(A,'t'),m(V,'t'))+' (vorher)') if A and V else 'offen',z(m(A,'c')) if A else 'offen','offen','',z(m(A,'tex')) if A else 'offen','offen','',f"{m(A,'ms'):.1f}".replace('.',',') if A else 'offen','offen'])+' |'); continue
        for f in('t','c','tex','ms'): ges.setdefault((q,f),[]).append(m(B,f)/m(A,f))
        d=m(B,'t')/m(A,'t')
        out.append('| '+' | '.join([n,z(m(A,'t')),z(m(V,'t')) if V else '–',z(m(B,'t')),('**%s**' if d>1+ziel/100+.005 else '%s')%p(m(A,'t'),m(B,'t')),z(m(A,'c')),z(m(B,'c')),p(m(A,'c'),m(B,'c')),z(m(A,'tex')),z(m(B,'tex')),p(m(A,'tex'),m(B,'tex')),f"{m(A,'ms'):.1f}".replace('.',','),f"{m(B,'ms'):.1f}".replace('.',',')])+' |')
        if q=='high' and d>1.15:
            D={};S={}
            for a,b in zip(A,B):
                for s,L in((-1,a),(1,b)):
                    for kat,(tr,c) in L['teile'][0].items(): e=D.setdefault(kat,[0,0]);e[0]+=s*tr/3;e[1]+=s*c/3
            alt={x[0] for a in A for x in a['teile'][1]}
            for b in B:
                for name,w in b['teile'][1]:
                    if name not in alt:
                        if name not in S or S[name][0]<w[0]: S[name]=w
            U.append((n,p(m(A,'t'),m(B,'t')),sorted(D.items(),key=lambda x:-x[1][0])[:3],sorted(S.items(),key=lambda x:-x[1][0])[:3]))
f=['# Leistungsvergleich: vor dem Grafik-Umbau gegen grafik-modelle','',
f"Alt: `origin/main` bc5b89d. Vorher: `grafik-modelle` {rd('wzD_perf/vorher/stand.txt')} (nur vier Strecken gemessen). Jetzt: `grafik-modelle` {rd('wzD_perf/stand.txt')}. Gemessen am 23.12.2026 mit `tools/pruefen/leistung.js`.",'',
'Je Strecke drei feste Stellen (2 %, 36 %, 70 % der Runde nach dem alten Stand, in allen Ständen an denselben Weltkoordinaten), Kamera 2,2 m über der Fahrbahn, 1250 × 625, volles Feld, trocken. Zahlen sind Mittelwerte der drei Stellen, andere Stellen der Runde können abweichen.','',
'Dreiecke, Aufrufe und Texturen hängen nicht von der Auslastung des Rechners ab. **Die Bildzeit ist unter Last gemessen** (andere Testläufe liefen gleichzeitig, Median aus 7 Messreihen je Stelle) und taugt nur als grober Anhalt.']
if ges: f+=['',f"**Im Mittel über {len(ges[('high','t')])} Strecken:** "+'; '.join(('hoch' if q=='high' else 'niedrig')+': '+', '.join(f'{b} {(st.mean(ges[(q,a)])-1)*100:+.0f} %' for a,b in(('t','Dreiecke'),('c','Aufrufe'),('tex','Texturen'),('ms','Bildzeit'))) for q in('high','low') if (q,'t') in ges)]
f+=out
if U:
    f+=['','## Verursacher bei mehr als 15 % Zuwachs (Grafik hoch)','','Gruppen: Unterschied zu alt im Mittel der drei Stellen. Einzelnetze: höchster Wert an einer der Stellen, nur Netze, die es alt nicht unter den sechs größten gab. Schattendurchgang nicht enthalten.','']
    for n,a,D,S in U:
        f+=[f'- **{n}** ({a})','  - Gruppen: '+'; '.join(f'{q} {("+" if v[0]>0 else "")+z(v[0])}' for q,v in D)]
        if S: f+=['  - Einzelnetze: '+'; '.join(f"{nm(q)} ({z(v[0])} bei {v[2]}, {v[3]})" for q,v in S)]
f+=['','## Offen','',
'- „offen“ in den Tabellen heißt: nicht gemessen. Alle vier gemessenen Strecken liegen bei Grafik hoch auf dem jetzigen Stand über dem Ziel; niedrig ist nur auf dem vorherigen Stand gemessen.',
'- Vorbereiteter, aber **nie im Spiel gelaufener** Umbau: `docs/grafik/leistung-offen/einzelfilter-und-netzteilung.patch` (nur Syntax geprüft, nicht in index.html). Inhalt:',
'  - Bäume und Büsche einzeln statt je 360-m-Kachel auswählen: der Shader verwirft 3D-Bäume ab 118 m und Büsche ab 225 m ganz, gerechnet werden sie trotzdem (Barcelona, Stelle 2: 561.608 Dreiecke 3D-Bäume).',
'  - Volle Reifenstapel nur bis 32 m je Element, der Rest der Kachel in der mittleren Stufe (Spielberg, Stelle 3: noch 232.848). Das kann man sehen, bitte im Bild prüfen.',
'  - Netze mit unter 120 Stück oder nur einer Kachel bekommen ihre Fernstufe; Stufen, die Bauteile selbst anmelden, gehen in chunkInstances nicht mehr verloren.',
'  - Streckenweite Einzelnetze ab 16.000 Dreiecken räumlich teilen (Spielberg: ein Netz mit 93.132).',
'- Prüfskript dazu: `pixelvergleich.js` im selben Ordner (Bild mit und ohne Filter). Messwerte und Tabellenskript liegen daneben; `tabelle.py` hat noch Pfade des alten Arbeitsordners.']
open('C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/wzD/docs/LEISTUNG-VERGLEICH.md','w',encoding='utf-8').write('\n'.join(f)+'\n');print(len(ges.get(('high','t'),[])),len(U))
