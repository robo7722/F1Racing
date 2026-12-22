from wzA_ex import *
import sys
k='mc'; KO,LI=korridor(k,3); X,_,_2=teile(k,V[k]); B=unary_union([x['p'].buffer(.5) for x in X if x['d']<200]); O=[]
for e in osm(k):
    t=e['tags']
    if t.get('leisure') in('park','garden'):
        r=ring(k,e,V[k])
        if r is None or len(r)<4: continue
        p=Polygon(r).buffer(0)
        if p.distance(LI)>150 or p.area<150: continue
        p=p.difference(KO).difference(B)
        for g in (p.geoms if hasattr(p,'geoms') else [p]):
            if g.area>150: g=Polygon(g.exterior).simplify(1); O.append([round(q*10) for pt in list(g.exterior.coords)[:-1] for q in pt]); print(t.get('name'),round(g.area),[round(c) for c in g.centroid.coords[0]])
s=open('wzA_src/data_mc.js').read()
W=json.loads(s[s.index('{'):-1]); W['G']=O; open('wzA_src/data_mc.js','w').write(s[:s.index('{')]+json.dumps(W,separators=(',',':'))+';')
