# Nachträge aus dem Luftbild vom 18.06.2025: Flächen, Wand Chapel, Tribünen, Hallen (Karten-Meter)
import json,re,numpy as np
S='/tmp/sil/';O=np.array([-199.077,-1304.15])
exec(open(S+'sil_kerb.py').read().split("G=cv2")[0])
def pt(s,l):return [float(np.interp(s%L,m,X)+np.interp(s%L,m,RX)*l-O[0]),float(np.interp(s%L,m,Z)+np.interp(s%L,m,RZ)*l-O[1])]
def nah(p,a=0,b=9e9):
    q=np.array(p)+O;return float(m[np.where((m>=a)&(m<=b),np.hypot(X-q[0],Z-q[1]),1e9).argmin()])
D,FREI,REIF,FL=json.load(open(S+'sil_ist0.json'))
weg={50,57,58,62,63,64,65,66,67,68,70,71};FL=[f for i,f in enumerate(FL) if i not in weg]
w=lambda P:[[round(a+O[0],1),round(b+O[1],1)] for a,b in P]
def neu(f,P):FL.append([f,0,w(P)])
def saum(f,R,q,rand=2.2):  # Fläche zwischen einer Randlinie R und der Fahrbahn (Seite q)
    a,b=nah(R[0]),nah(R[-1]);n=max(3,int(abs(b-a)/6));neu(f,R+[pt(s,q*(float(np.interp(s,m,W))+0.2)) for s in np.linspace(b,a,n)])
neu('a',[(1050,1123),(1092,1084),(1130,1061),(1165,1030),(1230,1030),(1230,1038),(1190,1067),(1179,1070.5),(1067.5,1123)])
neu('k',[(1062.5,1120),(1071,1114),(1095,1094),(1117.5,1081),(1140,1070),(1163.7,1059.5),(1174,1064.5),(1179,1070.5),(1155,1079),(1118.7,1096),(1092.5,1107.5),(1067.5,1123)])
neu('k',[(383.7,1619.5),(393.7,1617),(407.5,1631),(420,1644),(431,1658.7),(427.5,1660.7),(412.5,1648.7),(395,1631)])
saum('a',[(140,1365),(129,1395),(125,1425),(128,1455),(135,1485),(147,1507),(165,1525),(190,1545),(215,1556)],-1)
saum('a',[(453,1690),(462,1720),(470,1745),(478,1766),(484,1777),(500,1791),(515,1803),(532,1820),(552,1832),(572,1840),(600,1846)],-1)
neu('a',[(484,911),(506,880),(530,896),(508,927)])
from shapely.geometry import Polygon
from shapely.validation import make_valid
nF=len(FL);out=[]
nNeu=6
for i,(f,_,P) in enumerate(FL):   # spätere neue Flächen aus den früheren ausschneiden: nichts liegt doppelt
    G=make_valid(Polygon(P))
    for k in range(max(i+1,nF-nNeu),nF):
        if FL[k][0]!='x':
            G=G.difference(make_valid(Polygon(FL[k][2])))
    if f=='x':continue
    for g in getattr(G,'geoms',[G]):
        if g.geom_type=='Polygon' and g.area>12:
            g=g.simplify(.15)
            if g.interiors: print('Loch',i,f,len(g.interiors))
            out.append([f,0,[[round(a,1),round(b,1)] for a,b in g.exterior.coords[:-1]]])
FL=out
# Startaufstellung links: grüner Streifen rund 3 m, dahinter Asphalt bis ans Kiesbett (Luftbild 2025); Boxeneinfahrt als glatte Fläche
from shapely.ops import unary_union
from shapely.geometry import LineString
def bnd(a,b,l0,l1,q=-1):
    r=np.arange(a,b+1,4.);k=lambda s,l:tuple(np.array(pt(s,q*(float(np.interp(s%L,m,W))+l)))+O)
    e=lambda s:float(np.clip(min(s-a,b-s)/10,.12,1))
    return Polygon([k(s,l0) for s in r]+[k(s,l0+(l1-l0)*e(s)) for s in r[::-1]]).buffer(0)
gr=bnd(5646,5864,.2,4.4);zone=bnd(5640,5868,.2,16)
kies=unary_union([Polygon(P).buffer(0) for f,_,P in FL if f=='k'])
neuA=zone.difference(kies).difference(gr)
ein=Polygon(w([(201,1341),(193.5,1355),(194.5,1369),(203,1383.6),(214,1393),(226,1402),(240,1410),(262,1433),(282,1452),(300,1452),(272,1424),(246,1399.6),(233,1386),(224,1372),(217,1355),(215.4,1334),(208,1334)])).buffer(0)
rot=Polygon(w([(214,1331),(216,1337),(210,1351),(200,1351),(203,1341)])).buffer(0)
FL=[f for f in FL if not(f[0]=='ct' and Polygon(f[2]).area>800)]
def ab(G,f):
    for g in getattr(G,'geoms',[G]):
        if g.geom_type=='Polygon' and g.area>6:
            g=g.simplify(.08);out.append([f,0,[[round(a,1),round(b,1)] for a,b in g.exterior.coords[:-1]]])
out=[]
weg_=unary_union([gr,zone.difference(kies),ein,rot])
for f,_,P in FL:
    G=Polygon(P).buffer(0)
    ab(G if f=='k' else G.difference(weg_),f)
ab(neuA,'a');ab(ein.union(rot).difference(kies),'a');ab(gr,'ct')
# Grassplitter zwischen Asphalt und Kies schließen, nicht neben der Fahrbahn
X_=np.interp(np.arange(0,L,2),m,X);Z_=np.interp(np.arange(0,L,2),m,Z)
bahn=LineString(list(zip(X_,Z_))+[(X_[0],Z_[0])]).buffer(12)
U_=unary_union([Polygon(P).buffer(0) for _,_,P in out]);C=U_.buffer(3).buffer(-3).buffer(0).difference(U_.buffer(.03)).difference(bahn)
from shapely.geometry import Polygon as _P
loch=unary_union([_P(r) for g in getattr(U_,'geoms',[U_]) for r in g.interiors if _P(r).area<160] or [_P()]).difference(bahn)
n0=len(out);ab(unary_union([C,loch]).difference(U_),'a');print('Splitter geschlossen',len(out)-n0,round(C.area),round(loch.area))
FL=out
FREI[4]=[-1,3592,4032,None,[p for p in FREI[4][4] if p[1]<1030-1304.15]+w([(1230,1039.5),(1212,1054),(1190,1067.5),(1150,1083),(1118.7,1096),(1095,1107)])]
W0=D['W'][0];k=[i for i,r in enumerate(W0) if r and 4040<=r[0]<4140];W0[k[0]:k[-1]+1]=[[4032,28.4],[4070,26.6],[4094,21.8],[4116,17.6]]
REIF=[r for r in REIF if r[0]!=4]+[[4]+w([(1190,1067.5),(1096,1106.5)])]
json.dump([D,FREI,REIF,FL],open(S+'sil_ist.json','w'))
# Tribünen: Achse (Karten-Meter), Tiefe, Art (0 Dach, 1 offen, 3 Erdhang mit Bänken, 5 Gerüst)
T=[([(196,1241),(127,1335)],17,0),([(114,1349),(94,1376),(85,1419),(91,1467),(113,1510),(150,1545)],19,0),([(432,930),(335,1050)],17,0),([(332.5,1053),(290,1110)],15,5),([(286.5,1133),(251,1181)],14,5),
([(548,1028),(645,1040)],13,0),([(501,853),(556,893)],13,5),([(617,887),(741,846)],12,5),([(783,833),(841,782)],13,5),([(853,774),(908,727)],14,0),
([(917,578),(995,610)],14,5),([(1007,614),(1043,616)],22,5),([(297,289),(227,445)],15,0),([(364,174),(316,251)],16,0),([(438,116),(367,172)],17,0),([(518,88.5),(614,78.5)],13,0),
([(254,462),(265,490),(299,519),(331,554)],11,6),([(949,58),(1022,59.5)],13,0),([(945,76),(985,72.5),(1027,81)],8,6),
([(1041,61.5),(1083,97.5)],12.5,0),([(1095,116.5),(1114,182.5)],12.5,0),([(1081,126),(1095,187),(1097,245),(1097,295)],8,6),([(1113,211),(1113,252)],17,5),
([(1208,800),(1219,880),(1240,1004)],18,0),([(1090.7,1143),(1198,1108.7)],12,5),([(707,1836),(646,1914)],17,5),([(562,1914.7),(635,1915)],17,5),([(463,1842),(489,1866)],15,5),([(495,1871),(555,1911)],14,5),
([(248,1629),(361,1726)],14,5),([(157,1553),(204,1592)],14,5),([(771,1544),(747,1588)],18,0),([(718,1646),(696,1685)],14,5)]
K=[]
for P,b,art in T:
    for p,q in zip(P,P[1:]):
        p,q=np.array(p),np.array(q);l=np.hypot(*(q-p));n=max(1,round(l/52));r=np.arctan2(*(q-p)[::-1])
        for i in range(n):
            c=p+(q-p)*(i+.5)/n+O;K.append([round(c[0],1),round(c[1],1),round(float(r),3),round(l/n,1),b]+([art] if art else []))
print(len(K),'Tribünenstücke')
H={'Halle Copse':([(985,338),(1006,338),(1024,568),(1001,569)],7),'Halle Farm':([(468,1011),(529,1011),(529,1034),(468,1034)],6.5),'Halle Stowe':([(498,1612),(522.5,1595),(578,1684),(553.5,1700)],8),'Halle Vale':([(333,1467),(342,1461),(419,1561),(410,1568)],6.5)}
f='/home/user/F1Racing/index.html';s=open(f,encoding='utf8').read()
j=lambda o:re.sub(r'\.0(?=[,\]])','',json.dumps(o,separators=(',',':'),ensure_ascii=False))
i=s.index('const STAND_KARTE');k=s.index('"sil":',i);_,e=json.JSONDecoder().raw_decode(s[k+6:]);s=s[:k+6]+j(K)+s[k+6+e:]
i=s.index('const SIL_B = ')+14;B_,e=json.JSONDecoder().raw_decode(s[i:]);B_['klein']=[q for q in B_['klein'] if q[3]!=3]+[[n,h,w(P),3] for n,(P,h) in H.items()];s=s[:i]+j(B_)+s[i+e:]
j2=lambda o:re.sub(r'\.0(?=[,\]])','',json.dumps(o,separators=(', ',': ')))
t='/* Silverstone (24.12.): Ränder, freie Wände, Reifenmauern und Flächen aus den Luftbildern vom 29.06.2018 und 18.06.2025 und den Absperrungen der Karte (tools/gelaende/silverstone_*.py), Aufbau wie MONZA_RAND */\n'
t+='const SIL_RAND = { mitte: true, nah: 1.3,\n  S: '+j2(D['S'])+',\n  W: ['+j2(D['W'][0])+',\n    '+j2(D['W'][1])+'],\n  A: [[], []], G: [[], []], B: [[], []] };\n'
t+='const SIL_FREI = [\n  '+',\n  '.join(j2(q) for q in FREI)+'];\n'+'const SIL_REIF = '+j2(REIF)+';\n'
t+='const SIL_FLAECHE = [ /* Punkte in Weltkoordinaten */\n  '+',\n  '.join(j2(q).replace('"',"'") for q in FL)+'];\n'
s=re.sub(r'/\* Silverstone \(24\.12\.\): Ränder, freie.*?const SIL_FLAECHE = .*?\]\]\];\n',lambda _:t,s,flags=re.S)
s=s.replace("kk === 'hun' || kk === 'mtl';","kk === 'hun' || kk === 'mtl' || kk === 'sil';")
s=s.replace("stands: [[-250, -50, 'opp', 44], [5560, 5800, 'out', 40]]","stands: []")
open(f,'w',encoding='utf8').write(s)

# Kartenhäuser, die in Tribünen oder Hallen stecken
U=json.load(open('/home/user/F1Racing/umfeld.json'))['sil']['g'];Q=[Polygon(w(P)) for P,h in H.values()]
for q in K:
    c,n=np.cos(q[2]),np.sin(q[2]);l,b=q[3]/2,q[4]/2;Q.append(Polygon([(q[0]+c*u*l-n*v*b,q[1]+n*u*l+c*v*b) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]))
R=[[442.1,-1256.4,2]]
for g in U:
    c,n=np.cos(g[2]),np.sin(g[2]);l,b=g[3]/2,g[4]/2;P=Polygon([(g[0]+c*u*l-n*v*b,g[1]+n*u*l+c*v*b) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))])
    if any(P.intersects(q) for q in Q):R.append([g[0],g[1],2]);print('Haus',g)
s=open(f,encoding='utf8').read();s=re.sub(r'const WEG = \{ (sil: \[.*?\] /\* Tribünen und Hallen 2025 \*/, )?',lambda _:'const WEG = { sil: '+j(R)+' /* Tribünen und Hallen 2025 */, ',s,count=1)
open(f,'w',encoding='utf8').write(s)
