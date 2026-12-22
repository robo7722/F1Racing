# erzeugt OSM_VEGAS (alle Bauten am Strip, lagegenau) aus wzE_osm.json
import json,re,numpy as np
from shapely.geometry import Polygon,LineString,Point,MultiPolygon
from shapely.ops import unary_union,linemerge,polygonize
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/'
o=json.load(open(S+'wzE_osm.json'))['o']; ways={e['id']:e for e in o if 'p' in e}
allw=json.load(open(S+'wzE_osm.json'))
D=json.load(open(S+'osm/g_vegas.json')); PP=D['PP']; W=np.maximum(D['W'],D['WR'])
kor=unary_union([LineString([PP[i],PP[(i+1)%len(PP)]]).buffer(max(W[i],W[(i+1)%len(PP)])+5.5) for i in range(len(PP))])
line=LineString(PP+[PP[0]])
def P(i): 
    e=ways[i]; g=Polygon(e['p']); return g if g.is_valid else g.buffer(0)
T={ # Türme: id -> (Art, Höhe)
'25723909':('bell',120),'25723910':('bell2',100),'134944648':('caes',133),'1176928048':('caes',111),'126267789':('caes',107),'134949102':('caes2',71),'134949098':('caes2',52),'134949101':('caes2',45),'134949402':('caes2',40),
'30618090':('vene',145),'111322067':('vene2',99),'30424125':('pala',196),'205501268':('wynn',187),'27910891':('enco',192),'111380664':('trum',195),'27727143':('mira',102),'27727145':('tisl',112),'27831697':('pari',112),
'115766957':('flam2',83),'115766962':('flam',83),'115773426':('linq',66),'111367828':('harr',109),'128632721':('harr2',72),'27897921':('hors',80),'27897922':('hors2',80),'27897905':('cosm2',184),'134795273':('cosm',184),
'134921373':('plan',122),'134930092':('aria',183),'134930091':('aria2',65),'134930090':('aria',163),'134930088':('aria2',100),'52134834':('veer',132),'52134835':('veer',132),'52175577':('vdar',174),
'95223224':('sign',145),'95223231':('sign',145),'95223232':('sign',145),'358923855':('mari',128),'1582512320':('elar',183),'27831695':('park',110),'115093734':('mgmg',89),'52194829':('wald',164),'135298867':('plat',62),
'27897911':('polo',60),'543423252':('west',52),'543423254':('west',52),}
SO={ # Sockelbauten: id -> (Art, Höhe)
'33974140':('s_paris',13),'33974142':('s_park',27),'33959894':('s_ti',15),'33992535':('s_park',12),'34068416':('s_forum',17),'115672893':('s_caes',14),'34000287':('s_hell',9),'52134608':('s_crys',30),'1421481100':('s_arte',18),
'180584255':('s_fash',20),'180584269':('s_pala',26),'181282568':('s_royal',15),'313625620':('s_harr',18),'128622185':('s_harr',19),'115771295':('s_linq',17),'116761428':('s_flam',14),'116761035':('s_flam',20),'61239326':('s_crom',34),
'115673549':('s_hors',9),'1582510992':('s_hors',17),'115670777':('s_mile',18),'1255028419':('s_harm',14),'472669744':('s_cosm',34),'33957359':('s_mira',9),'135291730':('s_wynn',13),'115766957x':('x',0),
'115771879':('s_park',19),'111367853':('s_park',22),'543423255':('s_park',9),'115768211':('s_park',26),'25718288':('s_park',11),'111367819':('s_expo',22),'115670770':('s_mile',20),'111322079':('s_wynn',18)}
REL=json.load(open(S+'wzE_rel.json')); out=[]; benutzt=[]
def rund(g): return [[round(float(x),1),round(float(y),1)] for x,y in list(g.exterior.coords)[:-1]]
def rel(i):
    L=[LineString(p) for p,ro in REL[i] if ro!='inner']; return max(polygonize(unary_union(L)),key=lambda g:g.area)
TU=[]
def nimm(g,art,h,tol):
    if art=='s_paris': g=g.difference(Polygon([(-650,421),(-557,421),(-557,477),(-650,477)]))
    if art[:2]=='s_':
        for t in TU:
            if t.intersects(g): g=g.union(t.buffer(3,join_style=2).intersection(g.buffer(5)))
    g=g.difference(kor)
    gs=[g] if g.geom_type=='Polygon' else list(getattr(g,'geoms',[]))
    for q in gs:
        q=q.simplify(tol)
        if q.geom_type!='Polygon' or q.area<120: continue
        out.append([art,h,rund(q)]); benutzt.append(q)
tuerme=[]
for i,(a,h) in T.items():
    if i not in ways: print('fehlt',i); continue
    g=P(i)
    if a=='harr': g=g.buffer(3).buffer(-6).buffer(3)
    nimm(g,a,h,.9 if a in('wynn','enco','trum','bell','aria','aria2','vdar','elar') else 1.2); tuerme.append(g); TU.append(g)
    if a=='bell': nimm(g.intersection(Point(-966,374).buffer(92)).buffer(-.9),'bellk',138,.9)
for i,a,h in (('r1599958','s_bell',13),('r4649048','f',12),('r6930149','f',12),('r6138879','f',30),('r1606512','s_mile',18),('r7770314','s_vene',22)):
    try: nimm(rel(i),a,h,1.5)
    except Exception as x: print(i,x)
for i,(a,h) in SO.items():
    if i in ways: nimm(P(i),a,h,1.5)
nimm(Polygon([(-750.6,682),(-697,682),(-697,790),(-750.6,790)]),'s_cosm',28,1); nimm(P('114697074'),'arc',15,.5)
nT=len(out)
U=unary_union([b.buffer(1.0) for b in benutzt]); sp=Point(330,-534).buffer(125)
f=0
for e in o:
    t=e['t']
    if 'p' not in e or 'building' not in t or len(e['p'])<4: continue
    if t['building'] in('roof','carport','grandstand','bleachers','stands','construction','bridge') or 'Sphere' in t.get('name','') or e['id'] in('43875964','364846544','27831699','114697074','1198427833','1468774558'): continue
    g=P(e['id'])
    if g.geom_type!='Polygon' or g.area<160: continue
    d=g.distance(line)
    if d>430 or d>200 and g.area<450: continue
    if g.intersection(U).area>.15*g.area or g.intersects(sp): continue
    g=g.difference(kor.buffer(2)).difference(U)
    if g.geom_type!='Polygon' : g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') and len(g.geoms) else None
    if g is None or g.area<150: continue
    h=t.get('height'); h=float(re.findall(r'[\d.]+',h)[0]) if h and re.findall(r'[\d.]+',h) else float(t['building:levels'].split(';')[0])*3.3+1.2 if re.match(r'[\d.]+$',t.get('building:levels','')) else (11 if g.area>3000 else 7 if g.area>600 else 5)
    q=g.buffer(-1.2,join_style=2).buffer(1.2,join_style=2).simplify(2.0)
    if q.geom_type!='Polygon' or q.area<140: continue
    out.append(['f',round(h,1),[[round(x),round(y)] for x,y in rund(q)]]); U=U.union(q.buffer(1)); f+=1
print(nT,f,sum(len(b[2]) for b in out))
s=json.dumps(out,separators=(',',':')).replace('.0,',',').replace('.0]',']'); print(len(s)); open(S+'wzE_bauten.json','w').write(s)
from collections import Counter; print(Counter(b[0] for b in out))
