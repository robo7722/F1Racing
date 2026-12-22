import sys,os,json,math,numpy as np,urllib.request,xml.etree.ElementTree as ET; S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S)
import reg as m
K=sys.argv[1]; import math as _m; D,G,St,q=m.reg(K); e=json.load(open(K+'.json'))['elements']; A=[];B=[]
la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
for Q,t in St:
    for x in e:
        if len(x['geometry'])==len(Q) and x['tags']==t: Y=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); C.append((Y,np.array(Q,float),(np.array(Q)-Y@M0).mean(0)))
T0=np.array([c[2] for c in C]); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); C=[c for c in C if np.hypot(*(c[2]-T0[w]))<40]; M=np.linalg.lstsq(np.concatenate([np.c_[c[0],np.ones(len(c[0]))] for c in C]),np.concatenate([c[1] for c in C]),rcond=None)[0]; f=lambda lo,la:(np.array([lo-lo0,la-la0,1])@M).round(1).tolist()
I=np.linalg.inv(np.array([[*M[0],0],[*M[1],0],[*M[2],1]])); G=np.array(G,float); g0,g1=G.min(0)-420,G.max(0)+420; ec=[(np.array([a,b,1.])@I)[:2]+[lo0,la0] for a in (g0[0],g1[0]) for b in (g0[1],g1[1])]; ec=np.array(ec); BB='%.5f,%.5f,%.5f,%.5f'%(ec[:,0].min(),ec[:,1].min(),ec[:,0].max(),ec[:,1].max()); print('bbox',BB)
def _hol(a,b,c,d,t=0):   # dicht bebaute Orte: zu viele Punkte (HTTP 400) -> Gebiet vierteln
    try: return [ET.fromstring(urllib.request.urlopen(urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox=%.5f,%.5f,%.5f,%.5f'%(a,b,c,d),headers={'User-Agent':'map-lookup/1.0'}),timeout=60).read())]
    except urllib.error.HTTPError as e:
        if e.code!=400 or t>3: raise
        u,v=(a+c)/2,(b+d)/2; return sum([_hol(*q,t+1) for q in ((a,b,u,v),(u,b,c,v),(a,v,u,d),(u,v,c,d))],[])
import urllib.error; _T=_hol(*map(float,BB.split(','))); X=ET.Element('osm'); _s=set()
for _x in _T:
    for _e in _x:
        k=(_e.tag,_e.get('id'))
        if k not in _s: _s.add(k); X.append(_e)
nd={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in X.iter('node')}; geb=[];weg=[];flaeche=[]; 
for w in X.iter('way'):
    t={k.get('k'):k.get('v') for k in w.iter('tag')}; P=[f(*nd[n.get('ref')]) for n in w.iter('nd') if n.get('ref') in nd]
    if len(P)<2: continue
    c=np.mean(P,0); d=float(np.hypot(*(G-c).T).min())
    if 'building' in t: geb.append([t.get('name',''),t['building'],t.get('height') or t.get('building:levels') or '',round(d),P])
    elif t.get('highway') in ('service','track','residential','unclassified','tertiary','footway','path') : weg.append([t['highway'],t.get('surface',''),round(d),P])
    elif t.get('landuse') in ('forest',) or t.get('natural')in('wood',): flaeche.append(P)
json.dump({'geb':geb,'weg':weg,'wald':flaeche},open('umfeld_'+K+'.json','w')); print(len(geb),len(weg),len(flaeche)); 
for g in sorted(geb,key=lambda g:g[3])[:60]:
    P=np.array(g[4]); print(g[:4],P.mean(0).round().tolist(),np.ptp(P,0).round().tolist())
