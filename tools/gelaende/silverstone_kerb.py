import json,numpy as np,cv2
S='/tmp/sil/';F=4
x0,z0,w,h=json.load(open(S+'sil_karte.json'));B=cv2.imread(S+'sil_karte.png')
s=open('/home/user/F1Racing/index.html',encoding='utf8').read();i=s.index('{"gb-1948":')+11;a,_=json.JSONDecoder().raw_decode(s[i:]);HP=np.array(a['pts']);HW=np.array(a['hw'])
P=np.vstack([HP,HP[:1]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=d[-1];print(L)
m=np.arange(0,L,.25);X=np.interp(m,d,P[:,0]);Z=np.interp(m,d,P[:,1]);W=np.interp(m,d,np.r_[HW,HW[:1]])
A=np.array([q[:5] for q in json.loads(open(S+'sil_neu.txt').read()[6:-4])])
RX=np.interp(m,A[:,0],A[:,3]);RZ=np.interp(m,A[:,0],A[:,4]);n=np.hypot(RX,RZ);RX/=n;RZ/=n
G=cv2.cvtColor(B,cv2.COLOR_BGR2LAB).astype(np.float32)
for q in(-1,1):
    best=None
    for o in np.arange(-1.2,2.6,.25):
        u=((X+RX*(W+o)*q-x0)*F).astype(np.float32);v=((Z+RZ*(W+o)*q-z0)*F).astype(np.float32)
        l=cv2.remap(G[...,0],u[None],v[None],1)[0]
        hp=l-np.convolve(l,np.ones(17)/17,'same');st=np.sqrt(np.convolve(hp**2,np.ones(40)/40,'same'))
        best=st if best is None else np.maximum(best,st)
    K=best>17;r=[];k=0
    K=cv2.morphologyEx(K.astype(np.uint8)[None],cv2.MORPH_CLOSE,np.ones((1,49)))[0]
    while k<len(K):
        if K[k]:
            e=k
            while e<len(K) and K[e]:e+=1
            if e-k>56:r.append([int(m[k])+3,int(m[e-1])-3])
            k=e
        else:k+=1
    print('LR'[q>0],r)
