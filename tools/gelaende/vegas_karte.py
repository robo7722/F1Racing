# Karte <-> Spiel für Las Vegas: Ähnlichkeit an den Rennstrecken-Linien
import json,math,numpy as np
from scipy.spatial import cKDTree
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/'
D=json.load(open(S+'osm/g_vegas.json')); G=np.array(D['PP'])
def dicht(P,d=4):
    P=np.asarray(P,float);o=[]
    for a,b in zip(P[:-1],P[1:]):
        n=max(1,int(np.hypot(*(b-a))/d)); o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o)
la0,lo0=36.1147,-115.1690; c=math.cos(math.radians(la0))
m=lambda g:np.array([[(p['lon']-lo0)*111320*c,-(p['lat']-la0)*110950] for p in g])
E=json.load(open(S+'osm/vegas.json'))['elements']
R=[m(x['geometry']) for x in E if x['tags'].get('highway')=='raceway' and x['tags'].get('raceway')!='pitlane']
T=np.concatenate([dicht(r) for r in R]); Gd=dicht(np.r_[G,G[:1]]); tT=cKDTree(Gd)
# Karte->Spiel: x' = s*Rot*(x)+t
A=np.eye(2); b=np.array([342.,-496.])-m([dict(lat=36.12083,lon=-115.16177)])[0]
for it in range(80):
    X=T@A.T+b; d,i=tT.query(X); M=d<=np.quantile(d,min(.93,.5+it*.01)); a=T[M]; y=Gd[i[M]]; am=a.mean(0); ym=y.mean(0); U,Sg,Vt=np.linalg.svd((y-ym).T@(a-am)); Rn=U@np.diag([1,np.linalg.det(U@Vt)])@Vt; s=(Sg*[1,np.linalg.det(U@Vt)]).sum()/((a-am)**2).sum(); A=Rn*s; b=ym-A@am
d,_=tT.query(T@A.T+b); INFO=(s,math.degrees(math.atan2(A[1,0],A[0,0])),np.quantile(d,[.5,.9,1]))
zu=lambda g:m(g)@A.T+b
Ai=np.linalg.inv(A)
def geo(P): Q=(np.asarray(P,float)-b)@Ai.T; return np.stack([Q[:,0]/(111320*c)+lo0,la0-Q[:,1]/110950],1)
if __name__=='__main__': print(INFO,geo([[0,0]]))
