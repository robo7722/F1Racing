# Esri-Luftbild in Spielkoordinaten (eigene OSM-Einpassung aus ex.V) mit unseren Umrissen: python wzA_luft.py strecke x z halbbreite [zoom] out.jpg  (nur zum Vermessen)
import sys,math,io,json,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
from wzA_ex import V; from wzA_geo import K,D; from wzA_map import px
k=sys.argv[1]; X,Z,R=map(float,sys.argv[2:5]); zm=int(sys.argv[5]); out=sys.argv[6]; v=V[k]; _,lo,la,_s=K[k]
A=np.array([[v[2],-v[3]],[v[3],v[2]]]); I=np.linalg.inv(A)
def ll(x,z): q=I@np.array([x-v[0],z-v[1]]); return lo+q[0]/(D*math.cos(math.radians(la))),la-q[1]/D
n=2**zm*256
def P(x,z): a,b=ll(x,z); return (a+180)/360*n,(1-math.asinh(math.tan(math.radians(b)))/math.pi)/2*n
c=[P(X+a*R,Z+b*R) for a in(-1,1) for b in(-1,1)]; x0,y0=int(min(q[0] for q in c)//256),int(min(q[1] for q in c)//256); x1,y1=int(max(q[0] for q in c)//256),int(max(q[1] for q in c)//256)
W=Image.new('RGB',((x1-x0+1)*256,(y1-y0+1)*256))
def h(t):
    try: return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{zm}/{t[1]}/{t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read()))
    except Exception: return t,None
with ThreadPoolExecutor(6) as ex:
    for t,i in ex.map(h,[(i,j) for i in range(x0,x1+1) for j in range(y0,y1+1)]):
        if i: W.paste(i,((t[0]-x0)*256,(t[1]-y0)*256))
N=1000; o,p,q=P(X-R,Z-R),P(X+R,Z-R),P(X-R,Z+R); s=lambda t:(t[0]-x0*256,t[1]-y0*256); a,b,e=s(o),s(p),s(q)
W=W.transform((N,N),Image.AFFINE,((b[0]-a[0])/N,(e[0]-a[0])/N,a[0],(b[1]-a[1])/N,(e[1]-a[1])/N,a[1]),Image.BICUBIC); d=ImageDraw.Draw(W); f=lambda x,z:((x-X+R)/2/R*N,(z-Z+R)/2/R*N)
g0=50 if R>120 else 20
for g in range(int((X-R)//g0)*g0,int(X+R)+1,g0): d.line([f(g,Z-R),f(g,Z+R)],fill=(110,110,50)); d.text((f(g,0)[0]+2,2),str(g),fill='yellow')
for g in range(int((Z-R)//g0)*g0,int(Z+R)+1,g0): d.line([f(X-R,g),f(X+R,g)],fill=(110,110,50)); d.text((2,f(0,g)[1]+2),str(g),fill='yellow')
s=open(f'wzA_src/data_{k}.js',encoding='utf8').read(); Q=json.loads(s[s.index('= {')+2:s.rindex('}')+1])
def ri(r,c,w=1): L=[f(r[i]/10,r[i+1]/10) for i in range(0,len(r),2)]; d.line(L+[L[0]],fill=c,width=w)
for t in Q['T']: ri(t[-1],(0,255,255))
for a in Q['N'].values():
    if not a: continue
    for r in (a if isinstance(a[0],list) else [a]): ri(r,(255,0,255),2)
for q in sys.argv[7:]: x,z,r=map(float,q.split(',')); a=f(x-r,z-r); b=f(x+r,z+r); d.ellipse([*a,*b],outline=(0,255,0),width=2)
for l,dd,x,z,r,o in px(k)['stands']:
    c,q=math.cos(r),math.sin(r); L=[f(x+a*c+b*q,z-a*q+b*c) for a,b in((0,-l/2),(dd,-l/2),(dd,l/2),(0,l/2))]; d.line(L+[L[0]],fill=(255,160,0),width=3)
T=[f(*q[:2]) for q in px(k)['p']]; d.line(T+[T[0]],fill='red',width=2); W.save(out,quality=88)
