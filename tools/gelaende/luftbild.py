# luftbild.py strecke [x z halbe_breite [zoom]] (ohne Maße: ganze Strecke): Esri-Luftbild in Spielkoordinaten mit 20-m-Raster und Streckenlinie und, falls vorhanden, den Tribünen aus dem Spiel (nur zum Vermessen, nicht fürs Spiel). ZIEL=<datei> setzt den Ausgabenamen
import sys,os,math,json,io,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); k=sys.argv[1]; ganz=len(sys.argv)<5; X,Z,R=(0,0,0) if ganz else map(float,sys.argv[2:5]); z=int(sys.argv[5]) if len(sys.argv)>5 else 19; sys.argv=['x','mapzen','0']
import reg as m
D,G,St,q=m.reg(k); X,Z,R,z=(X,Z,R,z) if not ganz else ((min(p[0] for p in G)+max(p[0] for p in G))/2,(min(p[1] for p in G)+max(p[1] for p in G))/2,max(max(p[0] for p in G)-min(p[0] for p in G),max(p[1] for p in G)-min(p[1] for p in G))/2+90,17); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
for Q,t in St:
    for x in e:
        if len(x['geometry'])==len(Q) and x['tags']==t: C.append((np.array(Q)-np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0).mean(0))
T0=np.array(C); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0)
# Ausrichtung prüfen: Verschiebung so wählen, dass unsere Streckenlinie auf der OSM-Rennstrecke liegt (Tribünenringe allein ergaben in Shanghai 36 m Versatz); in Ausschnitten zusätzlich örtlich nachführen
from scipy.spatial import cKDTree
RW=[m.dicht(np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0) for x in e if x['tags'].get('highway')=='raceway' and len(x['geometry'])>1]
if RW:
    tr=cKDTree(np.concatenate(RW)); Gd=m.dicht(np.r_[np.array(G),np.array(G)[:1]]); gut=lambda P,t: (lambda d: np.median(d)+np.quantile(d,.85))(tr.query(P-t)[0]); alt=t0.copy()
    best=min(((gut(Gd[::4],alt+[a,b]),a,b) for a in range(-48,49,8) for b in range(-48,49,8))); t=alt+[best[1],best[2]]
    for st in (4,2,1,.5):
        for _ in range(6): t=min((t+[a*st,b*st] for a in (-1,0,1) for b in (-1,0,1)),key=lambda q:gut(Gd[::2],q))
    if gut(Gd,t)<gut(Gd,alt)-.5: t0=t
    Gl=Gd[np.hypot(*(Gd-[X,Z]).T)<max(R,150)*1.1] if R<400 else []
    if len(Gl)>20: _,a,b=min((np.quantile(tr.query(Gl-(t0+[a,b]))[0],.7)+.12*math.hypot(a,b),a,b) for a in range(-20,21,2) for b in range(-20,21,2)); t0=t0+[a,b]
    print(k,'Verschiebung',np.round(t0-alt,1),'Abstand Linie-Asphalt (Median, 90 %)',np.round(np.quantile(tr.query((Gl if len(Gl)>20 else Gd)-t0)[0],[.5,.9]),1))
else: print('keine Rennstrecke in der Kartendatei: Ausrichtung ungeprüft')
n=2**z; px=lambda x,y:((((x-t0[0])/M0[0,0]+lo0)+180)/360*n*256,(1-math.asinh(math.tan(math.radians((y-t0[1])/M0[1,1]+la0)))/math.pi)/2*n*256)
a,b=px(X-R,Z-R),px(X+R,Z+R); x0,y0=int(a[0]//256),int(a[1]//256); nx,ny=int(b[0]//256)-x0+1,int(b[1]//256)-y0+1; W=Image.new('RGB',(nx*256,ny*256))
def h(t):
    try: return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y0+t[1]}/{x0+t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read()))
    except Exception as x: return t,None
with ThreadPoolExecutor(6) as ex:
    for t,i in ex.map(h,[(i,j) for i in range(nx) for j in range(ny)]):
        if i: W.paste(i,(t[0]*256,t[1]*256))
W=W.crop((int(a[0]-x0*256),int(a[1]-y0*256),int(b[0]-x0*256),int(b[1]-y0*256))).resize((1400,1400),Image.LANCZOS)
if os.environ.get('ROH'): W.save(os.environ['ROH']); json.dump([X,Z,R],open(os.environ['ROH']+'.json','w'))   # ohne Raster, für zelte.py
d=ImageDraw.Draw(W); f=lambda x,y:((x-X+R)/2/R*1400,(y-Z+R)/2/R*1400)
ST=20 if R<400 else 200
for g in range(int((X-R)//ST)*ST,int(X+R)+1,ST): d.line([f(g,Z-R),f(g,Z+R)],fill=(255,255,0) if g%100==0 else (120,120,60),width=1); d.text((f(g,0)[0]+2,2),str(g),fill='yellow')
for g in range(int((Z-R)//ST)*ST,int(Z+R)+1,ST): d.line([f(X-R,g),f(X+R,g)],fill=(255,255,0) if g%100==0 else (120,120,60),width=1); d.text((2,f(0,g)[1]+2),str(g),fill='yellow')
d.line([f(*p) for p in G],fill='red',width=2)
if os.path.exists(f'st_{k}.json') and os.path.getsize(f'st_{k}.json')>5:   # Tribünen aus dem Spiel (qc/grundrisse.js): Vorderkante gelb, Umriss magenta, Nummer
    for i,(x,y,r,l,t) in enumerate(json.load(open(f'st_{k}.json'))):
        c,s=math.cos(r),math.sin(r); q=[f(x+u*c+v*s,y-u*s+v*c) for u,v in ((0,-l/2),(0,l/2),(t,l/2),(t,-l/2))]; d.line(q+[q[0]],fill=(255,0,255),width=2); d.line(q[:2],fill=(255,230,0),width=4); d.text(((q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2),str(i),fill='cyan')
if os.environ.get('HAEUSER'):   # Häuser aus umfeld.json (orange) mit Nummer
    for i,q in enumerate(json.load(open(os.environ['HAEUSER']))[k]['g']):
        x,y,w,l,t=q[:5]; c,s=math.cos(w),math.sin(w); e=[f(x+u*c-v*s,y+u*s+v*c) for u,v in ((-l/2,-t/2),(l/2,-t/2),(l/2,t/2),(-l/2,t/2))]; d.line(e+[e[0]],fill=(255,150,0),width=3); d.text(e[0],str(i),fill='orange')
W.save(os.environ.get('ZIEL','../teil.jpg'))
