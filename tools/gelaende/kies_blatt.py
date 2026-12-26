import json,cv2,numpy as np,re,sys
from shapely.geometry import Polygon
from shapely.ops import unary_union
S=sys.argv[1]+'/' # Ordner mit cota_dat/mos.json und cota_mos_live.png
ls=open('/home/user/F1Racing/index.html',encoding='utf8').read().split('\n')
l=ls[2274]; d=json.loads(l[l.index('{'):l.rindex('}')+1])
z=ls[2271]; i=z.index('[[['); Z=json.JSONDecoder().raw_decode(re.sub(r'(?<![\d.])\.(\d)',r'0.\1',z[i:].replace('-.','-0.')))[0]
X0,Z0,F,w,h=json.load(open(S+'cota_dat/mos.json')); I=cv2.imread(S+'cota_mos_live.png')
f=lambda P:np.array([[(x-X0)*F,(y-Z0)*F] for x,y in P],np.int32)
for P in d['r']+d['d']: cv2.polylines(I,[f(P[0])],True,(255,120,60),1)
for P in d['g']: cv2.polylines(I,[f(P[0])],True,(0,255,255),2)
for P in Z: cv2.polylines(I,[f(P)],False,(255,0,255),2)
U=unary_union([Polygon(P[0]).buffer(4) for P in d['g']]); G=list(U.geoms); T=[]
for g in sorted(G,key=lambda g:-g.area):
  a,b,c,e=g.bounds
  if g.area<120: continue
  print([round(v) for v in g.bounds],round(g.area)); x0,z0,x1,z1=a-12,b-12,c+12,e+12
  c=I[max(0,int((z0-Z0)*F)):int((z1-Z0)*F),max(0,int((x0-X0)*F)):int((x1-X0)*F)]; k=min(640/c.shape[1],480/c.shape[0]); c=cv2.resize(c,None,fx=k,fy=k); o=np.zeros((480,640,3),np.uint8); o[:c.shape[0],:c.shape[1]]=c; cv2.putText(o,str(len(T)),(5,30),0,1,(0,0,255),2); T.append(o)
while len(T)%3: T.append(T[0]*0)
R=[np.hstack(T[i:i+3]) for i in range(0,len(T),3)]
for k in range(0,len(R),4): cv2.imwrite(S+f'gov{k//4}.jpg',np.vstack(R[k:k+4]))
