from wzA_ex import *
k='mc'; X,_,LI=teile(k,V[k],2.2); by={x['i']:x for x in X}; D=px(k)['p']; n=len(D); T=np.array([q[:2] for q in D]); Ls=n*2*px(k)['DS']
tun=(.4616*px(k)['L'],.5717*px(k)['L'])
def kor(rng,extra):
    P=[]
    for i in range(n):
        s=i*2*px(k)['DS']
        if not rng(s): continue
        a=T[i];b=T[(i+1)%n]; f=lambda i:((lambda t:np.array([-t[1],t[0]])/(np.hypot(*t) or 1))(T[(i+1)%n]-T[i-1])); r0,r1=f(i),f((i+1)%n); m=max(D[i][3],D[i][4],D[(i+1)%n][3],D[(i+1)%n][4])+extra
        P.append(Polygon([a+r0*m,b+r1*m,b-r1*m,a-r0*m]).convex_hull.buffer(.05))
    return unary_union(P)
KF=kor(lambda s:not(tun[0]<s<tun[1]),2.0); KT=kor(lambda s:tun[0]-2<=s<=tun[1]+2,1.2)
KO=KF.union(KT)
def R(p,tol=.6):
    if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area)
    p=Polygon(p.exterior).simplify(tol); return [round(q*10) for pt in list(p.exterior.coords)[:-1] for q in pt]
def teil(p,a=60): return [g for g in (p.geoms if hasattr(p,'geoms') else [p]) if g.geom_type=='Polygon' and g.area>a]
F=by[3317]['p'].difference(KF); N={}
N['faiT']=[R(g) for g in teil(F.intersection(KT.buffer(2.5)))]; N['faiF']=R(F,1.2); N['faiG']=[R(g) for g in teil(F.difference(KT.buffer(.3)))]
from shapely.geometry import Point
st=by[2675]['p'].difference(KO.buffer(1)).difference(LineString([(241,-95),(221,-81)]).buffer(6)); N['star']=[R(g,1) for g in teil(st)]; N['aud']=R(by[703]['p'].difference(KF),1)
N['cas']=R(by[2647]['p'].difference(KO),.6); N['hdp']=R(by[3321]['p'].difference(KO),.5); N['caf']=R(by[2638]['p'].difference(KO),.8); N['yc']=R(by[3320]['p'].difference(KO),.6); N['pal']=R(by[3306]['p'],.8); N['kap']=R(by[115]['p'],.4)
nm={x['n']:x for x in X}
N['mus']=R([x for x in X if x['n'].startswith('Musée Océanographique')][0]['p'],1)
for a in X:
    if 'Cathédrale' in a['n']: N['kat']=R(a['p'],1)
rock=Polygon([[-480,600],[-400,575],[-340,585],[-250,574],[-150,577],[-60,565],[30,551],[110,530],[180,488],[212,520],[205,590],[165,650],[100,715],[0,752],[-100,792],[-200,817],[-300,800],[-380,770],[-450,730],[-500,660]])
region=Polygon([T[i] for i in range(n) if 330<=i*2*px(k)['DS']<=760]+[T[i] for i in range(n) if 1850<=i*2*px(k)['DS']<=2330]).buffer(0)
stands=[]
for l,dd,x,z,r,o in px(k)['stands']:
    if not(-300<x<-270 and z<205): continue   # übrige Tribünen entfernt (Luftbild)
    c,s=math.cos(r),math.sin(r); stands.append(Polygon([(x+a*c+b*s,z-a*s+b*c) for a,b in((-1,-l/2-1),(dd+1,-l/2-1),(dd+1,l/2+1),(-1,l/2+1))]))
stands=unary_union(stands); SK={3317,2675,703,2647,3321,2638,3320,3306,115,715}
out=[]; weg=[]
for x in X:
    if x['i'] in SK or x['i']==2848 or math.hypot(x['p'].centroid.x-364,x['p'].centroid.y+329)<9 or x['part'] or x['A']<45: continue
    c=x['p'].centroid; ville=rock.buffer(-8).contains(c)
    if not ville and x['d']>105: continue
    if not ville and region.contains(c): continue
    if any(q in x['n'] for q in('Musée Océ','Cathédrale')) : continue
    if any(x['p'].intersection(by[q]['p']).area>.35*x['A'] for q in SK if q in by): continue
    p=x['p'].difference(KO).difference(stands)
    if ville: p=p.intersection(rock.buffer(-9))
    p=max(teil(p,40),key=lambda g:g.area,default=None)
    if p is None or p.area<x['A']*.4: weg.append((x['i'],x['n'],round(x['A']))); continue
    lv=num(x['t'],'building:levels',lev=1) or 0; hh=x['h'] if x['t'].get('height') else 0
    f=round(hh/3.3) if hh else round(lv) or (3 if ville else 5+x['i']%4 if x['A']<1500 else 4)
    if x['i']==2652: f=2
    if x['i']==194 or x['i']==2983 : f=6
    art='h' if x['t'].get('building') in('hotel',) and f<7 else 'v' if ville else 'm' if f>=8 or (x['i']%5==0 and x['A']>300) else 'b'
    if x['t'].get('building') in('school','hospital','public','commercial','retail'): art='o'
    if math.hypot(c.x-364,c.y+329)<9: art,f='o',1   # Vorfahrt des Fairmont: niedriger Glaspavillon (Foto)
    vv=x['i']%9
    if math.hypot(c.x+171,c.y-507)<6: f=2   # Restaurant an der Rascasse
    if math.hypot(c.x+121,c.y-498)<6: art,f='o',1
    if x['A']>4000 and -60<c.x<30 and 470<c.y<520: art,f,vv='b',6,1   # langer Bau am Quai Antoine Ier (Foto: lachsfarben, sechs Geschosse)
    d=x['d']; out.append([art,vv,min(f,26),R(p,.45 if d<60 else .9)])
pz=Polygon([(196,-212),(214,-232),(262,-292),(300,-322),(262,-345),(240,-326),(224,-256),(188,-281),(170,-262),(168,-236),(184,-214)]).difference(KO.buffer(.4)).difference(by[2647]['p'].buffer(-.5)).difference(by[2638]['p'].buffer(-.5)); N['platz']=R(max(teil(pz),key=lambda g:g.area),.4); print('Platz',round(max(teil(pz),key=lambda g:g.area).area))
_p=px(k)['p']; _q=[]
for _i in range(len(_p)):
    a,b,c=_p[_i-1],_p[_i],_p[(_i+1)%len(_p)]; f=lambda u,v:(lambda dx,dz,h:(-dz/h,dx/h))(v[0]-u[0],v[1]-u[1],math.hypot(v[0]-u[0],v[1]-u[1]) or 1); n0,n1=f(a,c),f(b,_p[(_i+2)%len(_p)])
    for sg,w in((-1,3),(1,4)): _q.append(Polygon([(b[0],b[1]),(b[0]+n0[0]*sg*(b[w]+.45),b[1]+n0[1]*sg*(b[w]+.45)),(c[0]+n1[0]*sg*(c[w]+.45),c[1]+n1[1]*sg*(c[w]+.45)),(c[0],c[1])]).buffer(.02))
KW=unary_union(_q)   # Fahrbahn bis genau hinter die Absperrung
qi=Polygon([(q[0],q[1]) for q in px(k)['p']]).buffer(0).intersection(box(-360,16,-150,450)).difference(KW); _q9=max(teil(qi),key=lambda g:g.area); _q9=Polygon(_q9.exterior).segmentize(9); N['quai']=[round(v*10) for c in list(_q9.exterior.coords)[:-1] for v in c]; print('Quai',round(max(teil(qi),key=lambda g:g.area).area),max(teil(qi),key=lambda g:g.area).bounds)
_n=lambda q:unary_union([Polygon([(z[i]/10,z[i+1]/10) for i in range(0,len(z),2)]).buffer(0) for z in (q if isinstance(q[0],list) else [q])])
tz=Polygon([(205,-172),(222,-126),(262,-150),(300,-186),(317,-215),(320,-248),(312,-262),(296,-268)]).difference(KO.buffer(1.5)).difference(_n(N['cas']).buffer(-.6)).difference(unary_union([_n(N[q]).buffer(1) for q in ('faiF','faiG','aud','star') if N.get(q)])); g=max(teil(tz),key=lambda g:g.area); N['terr']=R(g,.4); print('Terrasse',round(g.area),g.bounds,len(teil(tz)))
N['rock']=[round(q*10) for pt in list(rock.exterior.coords)[:-1] for q in pt]
H=[]; _da=set(id(x) for x in X if x['i'] in SK); _u=unary_union([Polygon([(q[3][i]/10,q[3][i+1]/10) for i in range(0,len(q[3]),2)]).buffer(1) for q in out]+[_n(N[q]).buffer(2) for q in N if N[q]])
for x in X:
    if x['part'] or x['i'] in SK or x['A']<60 or x['d']>900 or x['d']<60: continue
    p=x['p']; c=p.centroid
    if rock.contains(c) or p.intersects(_u) or p.distance(KO)<6: continue
    lv=num(x['t'],'building:levels',lev=1) or 0; hh=x['h'] if x['t'].get('height') else 0; A=x['A']
    f=round(hh/3.2) if hh else round(lv) or (3 if A<160 else 4+x['i']%3 if A<420 else 6+x['i']%5 if A<1600 else 4)
    r=p.minimum_rotated_rectangle; q=r if A/r.area>.74 else p; H.append([max(2,min(f,42)),x['i']%12,R(q,2.2)])
print('Hang',len(H),sum(len(q[2])//2 for q in H))
js='/* Gebäude um den Circuit de Monaco: Grundrisse und Geschosse aus OpenStreetMap (© OpenStreetMap-Mitwirkende, ODbL), Dezimeter; [Bauart, Spielart, Geschosse, Umriss] */\nconst WZA_MC = '+json.dumps(dict(T=out,N=N,H=H),separators=(',',':'))+';'
open('wzA_src/data_mc.js','w').write(js); print(len(out),sum(len(q[3])//2 for q in out),len(js),weg,{a:len(N[a])//2 if isinstance(N[a][0],int) else [len(q)//2 for q in N[a]] for a in N}); from collections import Counter; print(Counter(q[0] for q in out))
