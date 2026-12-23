# Häuser und Wege rund um die Nordschleife aus der offiziellen OSM-Schnittstelle (kleine Kacheln entlang der Strecke)
import json,time,urllib.request,xml.etree.ElementTree as ET,numpy as np,wzD_reg as R
P,ll,g,_=R.fit(); la,lo=g(P[:,0],P[:,1]); dy,dx=.0045,.007; Z=set()
for a,b in zip(la,lo):
    for u in(-.0042,0,.0042):
        for v in(-.0065,0,.0065): Z.add((int((a+u)/dy),int((b+v)/dx)))
Z=sorted(Z); print(len(Z),'Kacheln',flush=True)
# zu Blöcken 2x2 zusammenfassen
B={}
for a,b in Z: B.setdefault((a//2,b//2),1)
nd={};D={}; ok=0
for a,b in sorted(B):
    bb='%.5f,%.5f,%.5f,%.5f'%(b*2*dx,a*2*dy,(b*2+2)*dx,(a*2+2)*dy)
    for v in range(4):
        try: X=ET.fromstring(urllib.request.urlopen(urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox='+bb,headers={'User-Agent':'map-lookup/1.0'}),timeout=60).read()); break
        except Exception as x: print(bb,x,flush=True); X=None; time.sleep(8)
    if X is None: continue
    ok+=1
    for n in X.iter('node'): nd[n.get('id')]=(float(n.get('lat')),float(n.get('lon')))
    for w in X.iter('way'):
        t={k.get('k'):k.get('v') for k in w.iter('tag')}
        if 'building' in t or 'highway' in t: D[w.get('id')]=(t,[n.get('ref') for n in w.iter('nd')])
    time.sleep(1.2)
json.dump({'elements':[{'type':'way','id':i,'tags':t,'geometry':[{'lat':nd[r][0],'lon':nd[r][1]} for r in L if r in nd]} for i,(t,L) in D.items()]},open('wzD_osm/umfeld.json','w')); print('fertig',ok,len(B),len(D))
