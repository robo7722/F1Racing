import wzD_dgm as G,wzD_dom as O,wzD_reg as R,numpy as np,json,math
from scipy.spatial import cKDTree
exec(open('wzD_daten.py',encoding='utf-8').read().split("def rect(P):")[1].join(["def rect(P):",""]).split("chm=lambda")[0])
P,ll,g2,_=R.fit(); T=cKDTree(P); E=json.load(open(R.O+'umfeld.json'))['elements']; geo=lambda e:ll([p['lat'] for p in e['geometry']],[p['lon'] for p in e['geometry']])
H=[];N=[]
for e in E:
    k=e.get('tags',{})
    if 'building' in k and 'geometry' in e and k.get('castle:tower')is None:
        r=rect(geo(e)); d=T.query(r[:2])[0]; h=math.hypot(r[3],r[4])/2
        if k['building'] in('grandstand','roof','bleachers') or r[3]*r[4]<22: continue
        dorf=-1000<r[0]<-440 and 1400<r[1]<2240 and d>45
        if dorf or d>470 or d<h+9: continue
        # Ecken gegen Strecke
        H.append(r); N.append((k.get('name',''),k['building'],round(d),r[0],r[1],T.query(r[:2])[1]))
print('Häuser',len(H)); [print(n) for n in N if n[0] and ('otel' in n[0] or 'hotel' in n[1])]
def chm(x,z): return O.dom(x,z)-G.hoehe(x,z)
out=[]
A=np.array([[r[0],r[1]] for r in H]); 
for q in range(0,len(H),40):
    U=[]
    for r in H[q:q+40]:
        u,v=np.meshgrid(np.linspace(-.44,.44,8)*r[3],np.linspace(-.44,.44,8)*r[4]); c,s=math.cos(r[2]),math.sin(r[2]); U.append((r[0]+u*c-v*s,r[1]+u*s+v*c))
    X=np.stack([a for a,b in U]);Z=np.stack([b for a,b in U]); M=chm(X,Z)
    for r,m in zip(H[q:q+40],M):
        md=float(np.nanmedian(m)); 
        if not md>1.6: continue
        fl=1 if np.percentile(m,85)-np.percentile(m,25)<1.1 else 0
        out.append([round(float(r[0]),1),round(float(r[1]),1),round(float(r[2]),3),round(float(r[3]),1),round(float(r[4]),1),round(float(min(16,np.percentile(m,90))),1),fl])
W=[]
for e in E:
    k=e.get('tags',{}).get('highway')
    if not k or 'geometry' not in e or k=='raceway' or e['tags'].get('service') in('parking_aisle',) or e['tags'].get('tunnel') or e['tags'].get('bridge'): continue
    p=geo(e); d=T.query(p)[0]; L=[]; mx=360 if k in('service','track') else 520
    for q,dd in zip(p,d):
        dorf=-995<q[0]<-445 and 1385<q[1]<2195
        if dd<mx and dd>8 and not dorf: 
            if not L or math.hypot(q[0]-L[-1][0],q[1]-L[-1][1])>3: L.append([round(float(q[0])),round(float(q[1]))])
        else:
            if len(L)>1: W.append([{'track':2.8,'service':3.8,'secondary':7,'primary':7.5,'tertiary':6}.get(k,5.2),L]); 
            L=[]
    if len(L)>1: W.append([{'track':2.8,'service':3.8,'secondary':7,'primary':7.5,'tertiary':6}.get(k,5.2),L])
json.dump({'haus2':out,'weg2':W},open('wzD_osm/umf.json','w'),separators=(',',':')); print(len(out),len(W),sum(len(w[1]) for w in W),len(json.dumps(out)),len(json.dumps(W)))
