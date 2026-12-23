# wzD_luft.py x z r zoom ziel [osm] : Esri-Luftbild in Spielkoordinaten (nos) mit OSM-Linien
import sys,math,io,json,urllib.request,numpy as np,wzD_reg as R
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
X,Z,r=map(float,sys.argv[1:4]); z=int(sys.argv[4]); ziel=sys.argv[5]; P,ll,g2,q=R.fit(); n=2**z*256; W=1400
def px(la,lo): return (lo+180)/360*n,(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*n
gx,gz=np.meshgrid(np.linspace(X-r,X+r,W),np.linspace(Z-r,Z+r,W)); la,lo=g2(gx,gz); u,v=px(la,lo); x0,y0=int(u.min()//256),int(v.min()//256); nx,ny=int(u.max()//256)-x0+1,int(v.max()//256)-y0+1; B=Image.new('RGB',(nx*256,ny*256))
def h(t):
    try: return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y0+t[1]}/{x0+t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read())).convert('RGB')
    except Exception as x: return t,None
with ThreadPoolExecutor(6) as ex:
    for t,i in ex.map(h,[(i,j) for i in range(nx) for j in range(ny)]):
        if i: B.paste(i,(t[0]*256,t[1]*256))
A=np.array(B)[np.clip((v-y0*256).astype(int),0,ny*256-1),np.clip((u-x0*256).astype(int),0,nx*256-1)]; I=Image.fromarray(A); I.save(ziel.replace('.jpg','_roh.jpg'),quality=92); d=ImageDraw.Draw(I); f=lambda p:((p[0]-X+r)/2/r*W,(p[1]-Z+r)/2/r*W)
st=10 if r<80 else 20 if r<200 else 100
for g in range(math.ceil((X-r)/st)*st,int(X+r)+1,st): d.line([f((g,Z-r)),f((g,Z+r))],fill=(255,255,0) if g%(st*5)==0 else (120,120,60)); d.text((f((g,0))[0]+2,2),str(g),fill='yellow')
for g in range(math.ceil((Z-r)/st)*st,int(Z+r)+1,st): d.line([f((X-r,g)),f((X+r,g))],fill=(255,255,0) if g%(st*5)==0 else (120,120,60)); d.text((2,f((0,g))[1]+2),str(g),fill='yellow')
d.line([f(p) for p in P],fill='red',width=2)
if len(sys.argv)>6:
    for e in json.load(open(R.O+sys.argv[6]+'.json'))['elements']:
        t=e.get('tags',{}); G=[e['geometry']] if 'geometry' in e else [m['geometry'] for m in e.get('members',[]) if 'geometry' in m]; c='cyan' if t.get('barrier') or t.get('historic') else 'orange' if t.get('building') else 'magenta' if t.get('landuse')=='forest' else None
        if c:
            for g in G: d.line([f(p) for p in ll([p['lat'] for p in g],[p['lon'] for p in g])],fill=c,width=2)
I.save(ziel,quality=90); print(q)
