import sys,os,json,math,numpy as np,urllib.request,xml.etree.ElementTree as ET; S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S)
import reg as m
K=sys.argv[1]; import math as _m; D,G,St,q=m.reg(K); e=json.load(open(K+'.json'))['elements']; A=[];B=[]
la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
for Q,t in St:
    for x in e:
        if len(x['geometry'])==len(Q) and x['tags']==t: Y=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); C.append((Y,np.array(Q,float),(np.array(Q)-Y@M0).mean(0)))
T0=np.array([c[2] for c in C]); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); C=[c for c in C if np.hypot(*(c[2]-T0[w]))<40]; M=np.linalg.lstsq(np.concatenate([np.c_[c[0],np.ones(len(c[0]))] for c in C]),np.concatenate([c[1] for c in C]),rcond=None)[0]; f=lambda lo,la:(np.array([lo-lo0,la-la0,1])@M).round(1).tolist()
I=np.linalg.inv(np.array([[*M[0],0],[*M[1],0],[*M[2],1]])); G=np.array(G,float); g0,g1=G.min(0)-420,G.max(0)+420; ec=[(np.array([a,b,1.])@I)[:2]+[lo0,la0] for a in (g0[0],g1[0]) for b in (g0[1],g1[1])]; ec=np.array(ec); BB='%.5f,%.5f,%.5f,%.5f'%(ec[:,0].min(),ec[:,1].min(),ec[:,0].max(),ec[:,1].max()); print('bbox',BB)
r=urllib.request.urlopen(urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox='+BB+'',headers={'User-Agent':'map-lookup/1.0'}),timeout=60).read(); X=ET.fromstring(r); nd={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in X.iter('node')}; N={};geb=[];weg=[];flaeche=[]; 
for w in X.iter('way'):
    t={k.get('k'):k.get('v') for k in w.iter('tag')}; P=[f(*nd[n.get('ref')]) for n in w.iter('nd') if n.get('ref') in nd]
    if len(P)<2: continue
    c=np.mean(P,0); d=float(np.hypot(*(G-c).T).min())
    if t.get('natural') in ('water','sand','scrub','grassland','heath','dune') : (N.setdefault(t['natural'],[])).append(P)
    if 'building' in t: geb.append([t.get('name',''),t['building'],t.get('height') or t.get('building:levels') or '',round(d),P])
    elif t.get('highway') in ('service','track','residential','unclassified','tertiary','footway','path') : weg.append([t['highway'],t.get('surface',''),round(d),P])
    elif t.get('landuse') in ('forest',) or t.get('natural')in('wood',): flaeche.append(P)

# Mehrteilige Gewässer (Relationen): äußere Ringe
W={w.get('id'):[f(*nd[n.get('ref')]) for n in w.iter('nd') if n.get('ref') in nd] for w in X.iter('way')}
for r in X.iter('relation'):
    t={k.get('k'):k.get('v') for k in r.iter('tag')}
    if t.get('natural')=='water': N.setdefault('water',[]).extend(W[m.get('ref')] for m in r.iter('member') if m.get('role')=='outer' and len(W.get(m.get('ref'),[]))>3)
N['wood']=flaeche; json.dump(N,open('wasser_'+K+'.json','w')); print({k:len(v) for k,v in N.items()})
A=lambda P:abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
for P in sorted(N.get('water',[]),key=A,reverse=True)[:16]: print(round(A(P)),len(P),[round(v) for v in np.mean(P,0)],P[0]==P[-1])
