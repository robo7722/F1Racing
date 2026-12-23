from wzA_ex import *
k='baku'; X,KO,LI=teile(k,V[k]); by={x['i']:x for x in X}; KO,_=korridor(k,2.4)
stands=[]
for l,dd,x,z,r,o in px(k)['stands']:
    c,s=math.cos(r),math.sin(r); stands.append(Polygon([(x+a*c+b*s,z-a*s+b*c) for a,b in((-1,-l/2-1),(dd+1,-l/2-1),(dd+1,l/2+1),(-1,l/2+1))]))
KO=KO.union(unary_union(stands))
from shapely.geometry import Point
for q in ((162,-231),(149,-226),(356,-227),(369,-232),(40,-204),(-369,100),(-537,491)): KO=KO.union(LineString([q,LI.interpolate(LI.project(Point(*q))).coords[0]]).buffer(6))   # dort stehen Werbetafeln der Strecke
def R(p,tol=.7):
    if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area)
    p=Polygon(p.exterior).simplify(tol); return [round(q*10) for pt in list(p.exterior.coords)[:-1] for q in pt]
nm=lambda n:[x for x in X if n in x['n']][0]; N={}
N['gov']=R(nm('Hökum')['p'],1.6); N['flam']=[R(nm('Tower %d'%i)['p'],1) for i in (1,2,3)]; N['phil']=R(nm('Filarm')['p'].difference(KO),1.2); N['qiz']=R(nm('Qız')['p'],.6); N['isma']=R(nm('Milli Elmlər')['p'].difference(KO),1); N['mall']=R(nm('Park Bulvar')['p'].difference(KO),1.2)
SK={nm(n)['i'] for n in('Hökum','Filarm','Qız','Milli Elmlər','Park Bulvar','Baku City Circuit')}|{x['i'] for x in X if x['n'].startswith('Tower ') and x['h']>150}
spez=[nm(n)['p'] for n in('Hökum','Filarm','Qız','Milli Elmlər','Park Bulvar')]
old=Polygon([(-905,-60),(-640,-60),(-470,-25),(-360,40),(-330,170),(-395,330),(-560,440),(-640,520),(-900,430),(-925,200)])
out=[]; weg=[]; G=lambda n:any(q in n for q in('Hilton','JW','InterCont','Port Baku','Crescent City','World Business','Landmark-','Marriott'))
for x in X:
    if x['i'] in SK or x['A']<40 : continue
    if any(x['p'].intersection(q).area>.25*x['A'] for q in spez): continue
    c=x['p'].centroid
    if 850<c.x<1010 and -590<c.y<-470: continue   # Freiheitsplatz vor dem Regierungshaus ist frei (Foto)
    alt=old.contains(c) and x['h']<14 and x['A']<900; d=x['d']
    far=d>=115
    if far and not (x['h']>45 and d<800 and x['A']>300) and not (d<230 and x['A']>350 and not alt): continue
    if alt and d>85: 
        if not (x['A']>110 and d<190): continue
    p=x['p'].difference(KO); g=[q for q in (p.geoms if hasattr(p,'geoms') else [p]) if q.geom_type=='Polygon' and q.area>35]; p=max(g,key=lambda q:q.area,default=None)
    if p is None or p.area<x['A']*.45: weg.append((x['n'],round(x['A']))); continue
    lv=num(x['t'],'building:levels',lev=1) or 0; f=round(x['h']/3.7) if x['h'] else 0
    if not f: f=2 if alt else 4+x['i']%2 if x['A']>500 else 3
    st='g' if G(x['n']) or f>=16 else 'o' if alt else 's' if f>=8 else 'm' if x['A']<140 and not alt else 'l'
    if f<=1: f=1
    if alt: f=min(f,3)
    out.append([st,x['i']%8,min(f,48),R(p,.5 if d<60 else 1.1)])
_g=lambda r:Polygon([(r[i]/10,r[i+1]/10) for i in range(0,len(r),2)]).buffer(0)
gv=_g(N['gov']); from shapely.geometry import box
fp=unary_union([gv.convex_hull.buffer(9,join_style=2),Polygon([(846,-545),(872,-478),(985,-520),(962,-600)])]).difference(KO.buffer(1.2)).difference(gv.buffer(-.3)).difference(unary_union([_g(q[3]).buffer(.4) for q in out]))
fp=max(fp.geoms if hasattr(fp,'geoms') else [fp],key=lambda q:q.area); fp=Polygon(fp.exterior) if fp.interiors and max(Polygon(i).area for i in fp.interiors)<30 else fp; print('Platz',round(fp.area),len(fp.interiors)); 
if fp.interiors:   # Ring aufschneiden, Deckel kennt keine Löcher
    x0=gv.centroid.x; c=LineString([(gv.centroid.x,gv.centroid.y),(x0-60,gv.centroid.y-160)]).buffer(.05); fp=max((lambda q:q.geoms if hasattr(q,'geoms') else [q])(fp.difference(c)),key=lambda q:q.area); print('nach Schnitt',round(fp.area),len(fp.interiors))
N['fplatz']=R(fp,.3)
js='/* Gebäude um den Baku City Circuit: Grundrisse und Geschosse aus OpenStreetMap (© OpenStreetMap-Mitwirkende, ODbL), Dezimeter; [Bauart, Spielart, Geschosse, Umriss] */\nconst WZA_BAKU = '+json.dumps(dict(T=out,N=N),separators=(',',':'))+';'
open('wzA_src/data_baku.js','w').write(js); from collections import Counter; print(len(out),sum(len(q[3])//2 for q in out),len(js),Counter(q[0] for q in out),weg[:10])
