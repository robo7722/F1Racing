import json,re,math,numpy as np
from scipy.spatial import cKDTree
I='C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/wzD/index.html'; O='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/wzD_osm/'
def fit():
    t=open(I,encoding='utf-8').read(); i=t.index('"ns-1927":{',t.index('const TRACK_HD')); s=t[i:i+600000]; P=np.array(json.loads(re.search(r'"pts":(\[\[.*?\]\])',s).group(1)),float)[:,:2]
    la0,lo0=50.3557,6.9566; k=111320*math.cos(math.radians(la0)); T=[]
    for e in json.load(open(O+'strecke.json'))['elements']:
        g=np.array([[(p['lon']-lo0)*k,-(p['lat']-la0)*110574] for p in e['geometry']])
        for a,b in zip(g[:-1],g[1:]):
            n=max(1,int(np.hypot(*(b-a))/5)); T+=[a+(b-a)*q/n for q in range(n)]
    T=np.array(T); K=cKDTree(T); b=None; import os
    if os.path.exists(O+'fit.json'): f,A,t0,q=json.load(open(O+'fit.json')); b=(f,np.array(A),np.array(t0),q)
    for dx in (range(-600,601,150) if b is None else ()):
        for dz in range(-600,601,150):
            A=np.eye(2); t0=(T.min(0)+T.max(0))/2-(P.min(0)+P.max(0))/2+[dx,dz]
            for it in range(25):
                X=P@A.T+t0; d,j=K.query(X); M=d<=np.quantile(d,.85); a=P[M]; y=T[j[M]]; am,ym=a.mean(0),y.mean(0); U,S,V=np.linalg.svd((y-ym).T@(a-am)); R=U@V; sc=S.sum()/((a-am)**2).sum(); A=R*sc; t0=ym-A@am
            d,_=K.query(P@A.T+t0); f=np.median(d)
            if b is None or f<b[0]: b=(f,A,t0,np.quantile(d,.9))
    f,A,t0,q=b; json.dump([float(f),np.array(A).tolist(),np.array(t0).tolist(),float(q)],open(O+'fit.json','w')); Ai=np.linalg.inv(A)
    ll2g=lambda la,lo:(np.array([(np.asarray(lo)-lo0)*k,-(np.asarray(la)-la0)*110574]).T-t0)@Ai.T
    def g2ll(x,z): v=np.stack([np.asarray(x,float),np.asarray(z,float)],-1)@A.T+t0; return la0-v[...,1]/110574, lo0+v[...,0]/k
    return P,ll2g,g2ll,(f,q,math.hypot(*A[:,0]),math.degrees(math.atan2(A[1,0],A[0,0])))
