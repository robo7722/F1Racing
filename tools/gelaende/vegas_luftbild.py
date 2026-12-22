# wzE_luft.py x z R zoom aus.jpg : Luftbild in Spielkoordinaten mit OSM-Grundrissen und Strecke
import sys,math,io,json,urllib.request,numpy as np
import vegas_karte as g
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
X,Z,R=map(float,sys.argv[1:4]);z=int(sys.argv[4]);n=2**z*256
def px(P): q=g.geo(P);return np.stack([(q[:,0]+180)/360*n,(1-np.arcsinh(np.tan(np.radians(q[:,1])))/math.pi)/2*n],1)
a,b=px([[X-R,Z-R],[X+R,Z+R]]);x0,y0=int(a[0]//256),int(a[1]//256);nx,ny=int(b[0]//256)-x0+1,int(b[1]//256)-y0+1;W=Image.new('RGB',(nx*256,ny*256))
def h(t):
    try:return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y0+t[1]}/{x0+t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read()))
    except Exception:return t,None
with ThreadPoolExecutor(4) as ex:
    for t,i in ex.map(h,[(i,j) for i in range(nx) for j in range(ny)]):
        if i:W.paste(i,(t[0]*256,t[1]*256))
K=1500;W=W.crop((int(a[0]-x0*256),int(a[1]-y0*256),int(b[0]-x0*256),int(b[1]-y0*256))).resize((K,K));d=ImageDraw.Draw(W);f=lambda p:((p[0]-X+R)/2/R*K,(p[1]-Z+R)/2/R*K)
for e in json.load(open('wzE_osm.json'))['o']:
    t=e['t']
    if 'p' in e and ('building' in t or 'building:part' in t) and len(e['p'])>2: d.line([f(p) for p in e['p']],fill=(0,255,255) if 'building' in t else (255,0,255),width=2)
ST=50 if R<400 else 100
for q in range(int((X-R)//ST+1)*ST,int(X+R),ST): d.line([f((q,Z-R)),f((q,Z-R+R*.02))],fill='yellow',width=2);d.text((f((q,0))[0]+3,2),str(q),fill='yellow')
for q in range(int((Z-R)//ST+1)*ST,int(Z+R),ST): d.line([f((X-R,q)),f((X-R*.98,q))],fill='yellow',width=2);d.text((2,f((0,q))[1]+3),str(q),fill='yellow')
G=[f(p) for p in g.G];d.line(G+[G[0]],fill='red',width=3)
for i in range(0,len(G),20): d.text(G[i],str(i*6*2),fill=(255,120,120))
W.save(sys.argv[5],quality=85)
