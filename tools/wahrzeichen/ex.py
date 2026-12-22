# Auszug aus OSM: Gebäude/Gebäudeteile einer Strecke, mit Höhe, Farbe, Abstand; Umriss vereinfacht und um den Streckenkorridor beschnitten
import json,math,numpy as np
from shapely.geometry import Polygon,LineString,MultiPolygon,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from wzA_map import px,osm,ring
V=dict(sgp=[0,0,.99947,0],mc=[-378.83745, 270.67617, 0.99756, -0.00163],baku=[4.594,-3.474,.99784,-.000634])
def num(t,*ks,lev=3.7):
    for k in ks:
        try: return float(str(t[k]).split()[0].replace('m',''))*(lev if 'level' in k else 1)
        except: pass
def korridor(k,extra=2.0):
    D=px(k)['p']; T=np.array([q[:2] for q in D]); n=len(T); L=[]
    for i in range(n):
        a,b=T[i],T[(i+1)%n]; t=b-T[i-1]; t=t/(np.hypot(*t) or 1); r=np.array([-t[1],t[0]])   # rechts?
        L.append((T[i]+r*(D[i][3]+extra),T[i]-r*(D[i][3]+extra),T[i]+r*(D[i][4]+extra),T[i]-r*(D[i][4]+extra)))
    P=[]
    for i in range(n):
        A,B=L[i],L[(i+1)%n]; m=max(D[i][3],D[i][4])
        P.append(Polygon(np.vstack([A[2],B[2],B[1],A[1]])).convex_hull.buffer(.05))   # PX+RX*o: rechts = +R
    return unary_union(P),LineString(np.vstack([T,T[:1]]))
def teile(k,v,extra=2.0):
    KO,LI=korridor(k,extra); X=[]
    for i,e in enumerate(osm(k)):
        t=e.get('tags',{})
        if not('building' in t or 'building:part' in t) or t.get('building:part')=='no': continue
        r=ring(k,e,v)
        if r is None or len(r)<4: continue
        p=Polygon(r).buffer(0)
        if p.geom_type=='MultiPolygon': p=max(p.geoms,key=lambda g:g.area)
        if p.is_empty: continue
        h=num(t,'height','building:height') ; lv=num(t,'building:levels'); h=h if h else (lv or 0)
        X.append(dict(i=i,part='building:part' in t,n=t.get('name',''),h=h,m=num(t,'min_height','building:min_level') or 0,c=t.get('building:colour') or t.get('building:color') or '',rs=t.get('roof:shape',''),mat=t.get('building:material',''),p=p,d=p.distance(LI),A=p.area,t=t))
    P=[x for x in X if x['part']]; tr=STRtree([x['p'] for x in P])
    for x in X:
        if not x['part']:
            q=[P[j]['p'] for j in tr.query(x['p'])]; x['cov']=unary_union(q).intersection(x['p']).area/x['A'] if q else 0
    return X,KO,LI
def saub(p,KO,tol=.5):
    if KO is not None: p=p.difference(KO)
    if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area) if p.geoms else None
    if p is None or p.is_empty: return None
    p=Polygon(p.exterior).simplify(tol); return p if p.geom_type=='Polygon' and p.area>4 else None
