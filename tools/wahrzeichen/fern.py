# ferne Bebauung (alles, was die Nahexporte nicht enthalten) als H in WZA_BAKU / WZA_SGP: nach expbaku.py bzw. expsgp.py + boden.py aufrufen
import json,sys
from wzA_ex import *
from shapely.strtree import STRtree
def lauf(k,dmax,amin):
    X,KO,LI=teile(k,V[k]); f=f'wzA_src/data_{k}.js'; s=open(f,encoding='utf8').read(); i=s.index('= {')+2; j=s.rindex('}')+1; Q=json.loads(s[i:j]); P=lambda r:Polygon([(r[a]/10,r[a+1]/10) for a in range(0,len(r),2)]).buffer(0)
    da=[P(t[-1]) for t in Q['T']]+[P(r) for a in Q['N'].values() if a for r in (a if isinstance(a[0],list) else [a]) if len(r)>5]
    if k=='sgp': da.append(Polygon(json.load(open('wzA_bay.json'))))
    tr=STRtree(da); H=[]
    for x in X:
        p=x['p']; A=x['A']
        if k=='sgp' and 120<p.centroid.x<270 and 395<p.centroid.y<500: continue   # Promenade: im Luftbild frei
        if k=='sgp' and any(math.hypot(p.centroid.x-u,p.centroid.y-v)<r for u,v,r in ((138,508,60),(-267,51,62),(-310,143,60),(590,145,75),(250,890,75),(304,788,75),(336,688,75),(-360,-246,14),(-649,-156,30),(78,618,34),(-540,380,30))): continue   # von Hand gebaut
        if x['part'] and k!='sgp' or x['part'] and x['m']>3 or A<amin or x['d']>dmax or x['d']<14 or p.distance(KO)<4: continue
        if not x['part'] and x.get('cov',0)>.4: continue
        if any(da[q].intersection(p).area>.03*A for q in tr.query(p)): continue
        lv=num(x['t'],'building:levels',lev=1) or 0; hh=x['h'] if x['t'].get('height') else 0
        if k=='baku': alt=-900<p.centroid.x<-300 and -90<p.centroid.y<430; n=round(hh/3.5) if hh else round(lv) or ((2 if A<200 else 3) if alt else 3+x['i']%3 if A<500 else 5+x['i']%4)
        else: alt=0; n=round(hh/3.7) if hh else round(lv) or (3 if A<500 else 5+x['i']%4)
        r=p.minimum_rotated_rectangle; q=r if A/r.area>.76 else p; q=Polygon(q.exterior).simplify(1.4 if x['d']<250 else 2.4)
        if q.geom_type!='Polygon' or q.area<30: continue
        H.append([max(1,min(int(n),70)),x['i']%12+(12 if alt else 0),[round(v*10) for c in list(q.exterior.coords)[:-1] for v in c]])
    Q['H']=H; s=s[:i]+json.dumps(Q,separators=(',',':'),ensure_ascii=False)+s[j:]; open(f,'w',encoding='utf8').write(s); print(k,len(H),sum(len(h[2])//2 for h in H),len(s))
for k in sys.argv[1:]: lauf(k,*dict(baku=(800,60),sgp=(950,150))[k])
