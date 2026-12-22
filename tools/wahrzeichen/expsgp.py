from wzA_ex import *
k='sgp'; X,KO,LI=teile(k,V[k]); by={x['i']:x for x in X}; E=osm(k)
from shapely.geometry import Point
for q in ((128,-65),(26,-142)): KO=KO.union(LineString([q,LI.interpolate(LI.project(Point(*q))).coords[0]]).buffer(6))   # dort stehen Werbetafeln der Strecke
SKIP={75,76,1914,1915,1916,817,818,108,109,346,347,46,1042,1045,1387,48,242,853,854,855,857,859,860,861,862,863,865,197,1396,1397,1407,1410,1411,26,27,1907,972,1837,1082,1083,235,365,1288,1480,1653,1765,816,1162,811,1364,229,82,1903,1919,1578,1579,296,298,1682,1683,601,1468,1514,243,240,239,236,682}|set(range(1547,1578))|set(range(1607,1628))
O={}
def s(st,*ii,c=None,h=None):
    for i in ii: O[i]=(st,c,h)
s('p',9,1269,913); s('b',349,350,351,202,852,1265,1266,1267,1809,1453,1910,101,838,1704,1711,1705,591,594,1049); s('b',28,c='#8b9ab2'); s('p',36); s('g',42,1014,1259,1261,1262,1263,1258,1209)
s('M',69); s('k',367,969,963,915); s('m',378,1339,1340,659,368,c='#d9dbdc'); s('b',371,964,965,968,369,370,966,967,1457,1458,1454); s('G',1268)
s('k',916,*range(1437,1453)); s('p',1917); s('w',1037,1038,1039,1040,1041,1046,1047); s('b',*range(1471,1479),c='#c9c4b8'); s('k',1470); s('p',1463,1464,1465,1466,1469,1486,1487,1488,1489,1494,1496,971,1459); s('p',1485,846)
s('c',1084,1085,1086,686,687,909,c='#efe7d6'); s('f',1161,1163,1164,653,654,824,1398,c='#d8cfbd'); s('g',1733,1734,1730,1731,1735,1732,1727,1728,1729); s('s',1726,25,13,864); s('s',600,c='#e6e6e2'); s('g',1376,1380,1381,1386)
P=[(-1,'')]; cols=[]; out=[]; tot=0
W=[x for x in X if (x['part'] or x.get('cov',0)<.5) and ((x['d']<150 and x['A']>60) or (x['d']<450 and x['h']>28 and x['A']>60) or (x['h']>100 and x['A']>150))]
D=['g','b','s','z','k','g','b']
for x in W:
    i=x['i']
    if i in SKIP or (i not in O and x['p'].area<130 and x['d']>200): continue
    c0=x['p'].centroid
    if 60<c0.x<360 and 480<c0.y<1030: continue
    st,c,h=O.get(i,(None,None,None)); c=c or (x['c'] if x['c'].startswith('#') and len(x['c'])==7 else {'white':'#e6e6e2','grey':'#a4a8ac','lightgrey':'#c4c8cc','teal':'#4f7a80','orange':'#b87a50'}.get(x['c'],''))
    h=h or x['h']; 
    if h<2: continue
    if st is None:
        if x['rs']=='pyramidal' and h-x['m']<20: st='y'
        elif h-x['m']>=55 or h>90: st=D[i%7]
        elif h<20: st='f' if x['A']<700 else 'm'
        else: st='b' if i%2 else 's'
        if x['c']=='white' and 890<c0.x<1060: st='k'
    if c in('#921384A',): c=''
    p=saub(x['p'],KO,.6 if x['d']<130 else 1.2)
    if p is None or p.area<x['A']*.3: print('weg',i,x['n']); continue
    if not c: c=['#b9bfc4','#a9b2ba','#c8c0b2','#8fa0ae','#d2cdc2'][i%5]
    if c not in cols: cols.append(c)
    R=[round(q*10) for pt in list(p.exterior.coords)[:-1] for q in pt]; tot+=len(R)//2
    out.append([st,cols.index(c),round(x['m']),round(h),R])
def R(i,tol=1,kb=None,KOu=True):
    p=by[i]['p'] if kb is None else kb; p=saub(p,KO if KOu else None,tol); return [round(q*10) for pt in list(p.exterior.coords)[:-1] for q in pt]
pod=by[82]['p'].difference(by[817]['p'].buffer(1).union(by[818]['p'].buffer(1))); pods=[g for g in (pod.geoms if pod.geom_type!='Polygon' else [pod]) if g.area>250]
N=dict(sky=R(108,1.2),shopA=R(1682,1.5),shopB=R(1683,1.5),shopC=[],ful=R(1042,1.6),fulB=R(46,1.6),hall=R(1387,2),sup=R(242,2),src=R(26,1.2),scc=R(27,1.2),wat=R(601,.4),vic=R(1907,1.2),fly1=R(1916,.8),fly2=R(1915,.8),fly3=R(1914,.8),ns=R(1837,1.5),esp=[R(0,1,g) for g in pods])
sh=[x for x in X if x['n']=='The Shoppes at Marina Bay Sands'][0]['p'].difference(by[1682]['p'].union(by[1683]['p']).buffer(2)); sh=max(sh.geoms,key=lambda g:g.area) if sh.geom_type!='Polygon' else sh; N['shopC']=R(0,1.5,sh)
fd=[x for x in X if x['n'] in('Flower Dome','Cloud Forest')]; N['dome']=[R(0,2,x['p']) for x in fd]
bay=json.load(open('wzA_bay.json')); 
js='/* Gebäude um den Marina Bay Street Circuit: Grundrisse, Höhen und Farben aus OpenStreetMap (© OpenStreetMap-Mitwirkende, ODbL), Dezimeter; [Bauart, Farbe, von, bis, Umriss] */\nconst WZA_SGP = '+json.dumps(dict(F=cols,T=out,N=N),separators=(',',':'),ensure_ascii=False)+';'
open('wzA_src/data_sgp.js','w',encoding='utf8').write(js); print(len(out),tot,len(js),{a:sum(1 for q in out if q[0]==a) for a in set(q[0] for q in out)},[len(p)//2 for p in N['esp']],N['sky'])
