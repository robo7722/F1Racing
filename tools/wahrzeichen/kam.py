# Kamera aus Bildpunkten berechnen (Foto-Ansicht 1500x1000, Bildmitte 750/500) -> Position, Ziel, senkrechter Bildwinkel für 1000 px Höhe
import numpy as np,math,json
from scipy.optimize import least_squares
def loes(P,p0s,hmax=900):
    X=np.array([p[0] for p in P],float); U=np.array([p[1] for p in P],float)
    def proj(p):
        C=p[:3]; yaw,pit,f=p[3],p[4],p[5]*1000; d=X-C; fw=np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)]); r=np.array([-math.cos(yaw),0,math.sin(yaw)]); u=np.cross(r,fw); z=np.maximum(d@fw,1); return np.c_[750+f*(d@r)/z,500-f*(d@u)/z]
    best=None
    for C,T in p0s:
        for f in (.8,1.4,2.5,4,7):
            d=np.array(T,float)-C; p=[*C,math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2])),f]
            r=least_squares(lambda p:((proj(p)-U)/10).ravel(),p,x_scale=[50,10,50,.1,.05,.5],loss='soft_l1',max_nfev=600,bounds=([-9e3,1.5,-9e3,-9,-1.5,.3],[9e3,hmax,9e3,9,1.5,30]))
            if (best is None or r.cost<best.cost): best=r
    p=best.x; fw=np.array([math.sin(p[3])*math.cos(p[4]),math.sin(p[4]),math.cos(p[3])*math.cos(p[4])]); return p[:3],p[:3]+fw*100,math.degrees(2*math.atan(.5/p[5])),proj(p),U
def mbs():
    N=json.loads(open('wzA_src/data_sgp.js',encoding='utf8').read().split('const WZA_SGP = ')[1][:-1])['N']['sky']; S=[(N[i]/10,N[i+1]/10) for i in range(0,len(N),2)]; O={}
    from shapely.geometry import Polygon,LineString
    for n,(cx,cz,br,win) in dict(T1=(247.4,889.5,58,-55.2),T2=(303.9,787.5,58,-64.9),T3=(335.2,687.2,53,-74.2)).items():
        w=math.radians(win); e=np.array([-math.sin(w),math.cos(w)]); a=np.array([math.cos(w),math.sin(w)]); c=np.array([cx,cz]); l=Polygon(S).intersection(LineString([c-e*200,c+e*200])); m=np.array(l.centroid.coords[0]); O[n]=(m-e*12+a*br/2,m-e*12-a*br/2)
    return O
if __name__=='__main__':
    T=mbs(); W=lambda p,y:(p[0],y,p[1]); R={}
    R['mbs']=loes([((343,203,616),(248,118)),((215,203,931),(1326,165)),(W(T['T3'][0],192),(450,180)),(W(T['T3'][1],192),(652,198)),(W(T['T2'][0],192),(768,208)),(W(T['T2'][1],192),(974,212)),(W(T['T1'][0],192),(1092,215)),(W(T['T1'][1],192),(1306,214)),((138,0,508),(312,798))],[((-300,8,600),(260,90,760)),((-400,8,800),(260,90,760)),((-250,8,500),(260,90,760))])
    R['fly']=loes([((574.5,92,141.5),(735,360)),((574.5,163,141.5),(785,92)),((518.7,92,185.4),(540,385)),((630.3,92,97.6),(975,330)),((574.5,21,141.5),(735,628)),((260,223,-217),(1087,228))],[((700,80,260),(570,70,140)),((680,90,330),(570,70,140))])
    C=np.array([212.1,-231]); L=lambda x,y,z:(C[0]-.6*x-.8*z,44.7+y,C[1]+.8*x-.6*z)
    R['cas']=loes([(L(-10.6,32.2,-.4),(649,36)),(L(10.6,32.2,-.4),(1002,113)),(L(0,19.3,1.6),(851,297)),(L(-13.4,0,2.4),(556,762)),(L(13.4,0,2.4),(1144,762)),(L(-13.9,16.5,2.9),(561,328))],[(L(-6,2,40),L(0,14,0)),(L(-14,2,30),L(0,14,0))])
    R['gov']=loes([((946,52,-572),(838,333)),((966,52,-581),(968,333)),((947,52,-626),(1167,347)),((871,52,-540.5),(680,408)),((890,52,-549),(772,408))],[((1090,5,-540),(920,30,-590)),((1100,5,-500),(920,30,-590)),((1060,4,-520),(920,30,-590))],5)
    R['fla']=loes([((-1276,274,1034),(797,295)),((-1276,92,1034),(797,433)),((-1364,254,949),(907,330)),((-1299,248,871),(955,308)),((-1576,459,1865),(413,213)),((-1576,149,1865),(413,413))],[((-300,4,700),(-1300,150,1000)),((0,4,200),(-1300,150,1000)),((-100,4,900),(-1300,150,1000)),((500,4,100),(-1300,150,1000))],8)
    json.dump({k:[list(map(float,r[0])),list(map(float,r[1])),r[2]] for k,r in R.items()},open('wzA_kam.json','w'))
    for k,r in R.items(): print(k,np.round(r[0],1),'Ziel',np.round(r[1],1),'fov',round(r[2],1)); print(np.c_[r[3].round(),r[4]].tolist())
