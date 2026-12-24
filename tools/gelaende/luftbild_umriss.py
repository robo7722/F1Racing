# Esri-Luftbild an der Streckenlinie ausgerichtet (berichtigt den Versatz von luftbild.py). Aufruf: luftbild_umriss.py <strecke>; Ausschnitte [[x, z, halbe Breite], …] in scratchpad/wzC/<strecke>/fenster2.json, Ausgabe scratchpad/wzC_lx_<strecke>_0.jpg
# luftbild.py strecke x z halbe_breite [zoom]: Esri-Luftbild in Spielkoordinaten mit 20-m-Raster und Streckenlinie (nur zum Vermessen, nicht fürs Spiel)
import sys,os,math,json,io,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); k=sys.argv[1]; FE=json.load(open('../wzC/'+k+'/fenster2.json')); z=19; sys.argv=['x','mapzen','0']
import reg as m
if k!='mel':
    D,G,St,q=m.reg(k); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
    for Q,t in St:
        for x in e:
            if len(x['geometry'])==len(Q) and x['tags']==t: C.append((np.array(Q)-np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0).mean(0))
    T0=np.array(C); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0)
    
    from scipy.spatial import cKDTree
    Tw=np.concatenate([m.dicht(np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0) for x in e if x['tags'].get('highway')=='raceway' and len(x['geometry'])>1]); Gd=m.dicht(np.r_[np.array(G),np.array(G)[:1]]); tr=cKDTree(Tw); alt=t0.copy(); best=None
    def guete(t): d,_=tr.query(Gd-t); return np.median(d)+np.quantile(d,.85)
    for dx in range(-120,121,8):
        for dz in range(-120,121,8):
            v=guete(alt+[dx,dz])
            if best is None or v<best[0]: best=(v,alt+[dx,dz])
    for st in (4,2,1,.5):
        for _ in range(8):
            c=[(guete(best[1]+[a*st,b*st]),best[1]+[a*st,b*st]) for a in (-1,0,1) for b in (-1,0,1)]; best=min(c,key=lambda q:q[0])
    t0=best[1]; dd,_=tr.query(Gd-t0); print(k,'Verschiebung gegen luftbild.py',np.round(t0-alt,1),'Abstand alt',np.round(np.quantile(tr.query(Gd-alt)[0],[.5,.9]),1),'neu',np.round(np.quantile(dd,[.5,.9]),1))
    
else:
    G=m.lade('mel')['PP']; la0,lo0=-37.8497,144.968; M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); t0=np.array([-450+(lo0-144.96451)*M0[0,0],-3135-(la0+37.82155)*110574]); Gd=np.zeros((0,2))+0.
if k=='suz': z=int(os.environ.get('ZOOM','17'))
n=2**z; px=lambda x,y:((((x-t0[0])/M0[0,0]+lo0)+180)/360*n*256,(1-math.asinh(math.tan(math.radians((y-t0[1])/M0[1,1]+la0)))/math.pi)/2*n*256)

B=[]; tG=t0.copy()
for NR,(X,Z,R,*_) in enumerate(FE):
    Gl=Gd[np.hypot(*(Gd-[X,Z]).T)<320]; t0=tG.copy()
    if len(Gl)>20:
        ko=[(np.quantile(tr.query(Gl-(tG+[a,b]))[0],.7)+.12*math.hypot(a,b),a,b) for a in range(-30,31,2) for b in range(-30,31,2)]; _,a,b=min(ko); t0=tG+[a,b]; print(NR,X,Z,'örtlich',a,b)
    a,b=px(X-R,Z-R),px(X+R,Z+R); x0,y0=int(a[0]//256),int(a[1]//256); nx,ny=int(b[0]//256)-x0+1,int(b[1]//256)-y0+1; W=Image.new('RGB',(nx*256,ny*256))
    def h(t):
        try: return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y0+t[1]}/{x0+t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read()))
        except Exception as x: return t,None
    with ThreadPoolExecutor(6) as ex:
        for t,i in ex.map(h,[(i,j) for i in range(nx) for j in range(ny)]):
            if i: W.paste(i,(t[0]*256,t[1]*256))
    W=W.crop((int(a[0]-x0*256),int(a[1]-y0*256),int(b[0]-x0*256),int(b[1]-y0*256))).resize((1400,1400),Image.LANCZOS); d=ImageDraw.Draw(W); f=lambda x,y:((x-X+R)/2/R*1400,(y-Z+R)/2/R*1400)
    for g in range(int((X-R)//20)*20,int(X+R)+1,20): d.line([f(g,Z-R),f(g,Z+R)],fill=(255,255,0) if g%100==0 else (120,120,60),width=1); d.text((f(g,0)[0]+2,2),str(g),fill='yellow')
    for g in range(int((Z-R)//20)*20,int(Z+R)+1,20): d.line([f(X-R,g),f(X+R,g)],fill=(255,255,0) if g%100==0 else (120,120,60),width=1); d.text((2,f(0,g)[1]+2),str(g),fill='yellow')
    d.line([f(*p) for p in G],fill='red',width=2); 
    ImageDraw.Draw(W).text((20,20),f'{k} {NR}  {X:.0f},{Z:.0f}',fill='white',font_size=44); B.append(W.resize((760,760),Image.LANCZOS))
    

for b in range(0,len(B),6):
    T=B[b:b+6]; C=Image.new('RGB',(760*3,760*((len(T)+2)//3)))
    for i,t in enumerate(T): C.paste(t,(i%3*760,i//3*760))
    C.save(f'../wzC_lx_{k}_{b//6}.jpg',quality=85)
