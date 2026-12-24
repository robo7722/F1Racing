import json,numpy as np,cv2
exec(open('/tmp/sil/sil_kerb.py').read().split("G=cv2")[0])
Zs=np.load(S+'sil_seg.npz');reg=Zs['reg'].copy();bahn=Zs['bahn'];kies=Zs['kies'];asph=Zs['asph'];w_=json.load(open(S+'sil_w.json'))
# duenne innere Leitplanke Vale weglassen
px=lambda p:(int(round((p[0]-x0)*F)),int(round((p[1]-z0)*F)))
cv2.polylines(reg,[np.array([px(p) for p in[(232,1565),(288,1557),(312,1562),(328,1573)]],np.int32)],False,255,9)
R=np.maximum(reg,bahn)
cs,_=cv2.findContours(R,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cs=[c[:,0].astype(float)/F+[x0,z0] for c in cs if len(c)>800];print([len(c) for c in cs])
I=lambda T,s:np.interp(s%L,m,T)
def pt(s,l):return np.array([I(X,s)+I(RX,s)*l,I(Z,s)+I(RZ,s)*l])
def wd(q,s):return w_[str(q)][int(round((s%L)/4))%len(w_[str(q)])][0]
FR=[(-1,276,660),(-1,752,1084),(-1,1752,2128),(-1,2928,3060),(-1,3592,4040),(-1,4884,4964),(-1,5304,5488),
    (1,336,400),(1,692,1188),(1,1784,2400),(1,2932,3060),(1,3488,4052),(1,4900,5112),(1,5400,5720)]
out=[]
for q,a,b in FR:
    A=pt(a,q*wd(q,a));E=pt(b,q*wd(q,b));best=None
    for c in cs:
        da=np.hypot(*(c-A).T);de=np.hypot(*(c-E).T);i=da.argmin();j=de.argmin()
        if da[i]>3 or de[j]>3: continue
        p1=c[i:j+1] if i<=j else np.vstack([c[i:],c[:j+1]]);p2=(c[j:i+1] if j<=i else np.vstack([c[j:],c[:i+1]]))[::-1]
        for p in(p1,p2):
            # der Weg auf der richtigen Seite: Mittelpunkte liegen neben dem Abschnitt
            l=np.hypot(*np.diff(p,axis=0).T).sum()
            if best is None or l<best[0]:best=(l,p,da[i],de[j])
    if best is None: print('FEHLT',q,a,b,min(np.hypot(*(c-A).T).min() for c in cs),min(np.hypot(*(c-E).T).min() for c in cs));continue
    p=cv2.approxPolyDP((best[1]*100).astype(np.int32)[:,None],45,False)[:,0]/100
    print(q,a,b,round(best[0]),len(p),best[2:]);out.append([q,a,b,None,[[round(float(u),1),round(float(v),1)] for u,v in p[1:-1]]])
W=[]
for q in(-1,1):
    t=[];zone=[(a,b) for k,a,b in FR if k==q];P=[]
    for k in range(len(w_[str(q)])):
        s=k*4
        if any(a<s<b for a,b in zone):
            if P:t.append(P);P=[]
            continue
        if min(abs(s-1500),abs(s-4391))<14: continue
        P.append((s,min(78,w_[str(q)][k][0])))
    P.append((L,w_[str(q)][0][0]));t.append(P);r=[]
    for P in t:
        g=cv2.approxPolyDP(np.array([[u*10,v*100/4] for u,v in P],np.int32)[:,None],10,False)[:,0]  # 0.4 m quer
        r+=[[round(u/10),round(v*4/100,1)] for u,v in g.tolist()]+[None]
    W.append(r[:-1]);print(len(r))
# Flaechen
lab=cv2.cvtColor(cv2.bilateralFilter(B,9,30,9),cv2.COLOR_BGR2LAB).astype(int);tk=((lab[...,1]-128<-7)&(lab[...,2]-128<6)&(lab[...,0]>50)).astype(np.uint8)*255
nah=cv2.dilate(bahn,np.ones((2*26*F//2+1,)*2,np.uint8));E_=lambda d:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d))
tk[(R==0)|(nah==0)]=0;tk=cv2.morphologyEx(cv2.morphologyEx(tk,cv2.MORPH_OPEN,E_(5)),cv2.MORPH_CLOSE,E_(17));rand=cv2.dilate(bahn,E_(9))
def tl(M,mi):
    r=[]
    n,Lb,st,_=cv2.connectedComponentsWithStats(M,connectivity=4)
    for k in range(1,n):
        if st[k,4]<mi*F*F:continue
        x,y,wi,he,_a=st[k];sub=(Lb[y:y+he,x:x+wi]==k).astype(np.uint8)*255;sub=cv2.copyMakeBorder(sub,2,2,2,2,cv2.BORDER_CONSTANT)
        c,h_=cv2.findContours(sub,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);ho=[i for i in range(len(c)) if h_[0][i][3]>=0 and cv2.contourArea(c[i])>4*F*F]
        if ho:
            o=max(ho,key=lambda i:cv2.contourArea(c[i]));cx=int(c[o][:,0,0].mean());cy=int(c[o][:,0,1].mean())
            for cut in('v','h') if he<wi else('h','v'):
                A_=np.zeros_like(M);B_=np.zeros_like(M);full=(Lb==k)
                if cut=='v':s=x+cx-2;A_[:,:s+1]=full[:,:s+1]*255;B_[:,s:]=full[:,s:]*255
                else:s=y+cy-2;A_[:s+1]=full[:s+1]*255;B_[s:]=full[s:]*255
                r+=tl(A_,mi)+tl(B_,mi);break
        else:
            i=max(range(len(c)),key=lambda i:cv2.contourArea(c[i]));p=cv2.approxPolyDP(c[i],1.3,True)[:,0]
            if len(p)>3:r.append([[round((u+x-1.5)/F+x0,1),round((v+y-1.5)/F+z0,1)] for u,v in p.tolist()])
    return r
K=kies.copy();K[bahn>0]=0;tk[K>0]=0
As=asph.copy();As[tk>0]=255;As[K>0]=0;As[R==0]=0;As=cv2.morphologyEx(As,cv2.MORPH_OPEN,E_(7))
innen=cv2.erode(bahn,E_(5));As[innen>0]=0
# nur Reste, die nicht bloss der Fahrbahnsaum sind
n,Lb,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(np.where(cv2.dilate(bahn,E_(7))>0,0,As).astype(np.uint8),cv2.MORPH_OPEN,E_(9)))
kern=np.zeros_like(As)
for k in range(1,n):
    if st[k,4]>40*F*F:kern[Lb==k]=255
As=cv2.bitwise_and(As,cv2.dilate(kern,E_(21)))
T_=tk.copy();T_[innen>0]=0
FL=[['a',p] for p in tl(As,40)]+[['k',p] for p in tl(K,60)]+[['ct',p] for p in tl(T_,14)]
from collections import Counter;print(Counter(f for f,_p in FL),sum(len(p) for _f,p in FL))
json.dump(dict(W=W,FREI=out,FL=FL),open(S+'sil_tab.json','w'))
V=(B*.6).astype(np.uint8)
for f,p in FL:
    q=np.array([px(u) for u in p],np.int32);o=V.copy();cv2.fillPoly(o,[q],dict(a=(255,80,80),k=(0,160,255),ct=(120,255,0))[f]);V=cv2.addWeighted(o,.5,V,.5,0);cv2.polylines(V,[q],True,(255,255,255),1)
for q,a,b,_n,p in out:cv2.polylines(V,[np.array([px(u) for u in p],np.int32)],False,(0,0,255) if q<0 else (255,0,255),4)
for q in(0,1):
    P=W[q]
    for a,b in zip(P,P[1:]):
        if a and b:
            ss=np.arange(a[0],b[0]+1,2.);ww=np.interp(ss,[a[0],b[0]],[a[1],b[1]]);cv2.polylines(V,[np.array([px(pt(s,(1 if q else -1)*l)) for s,l in zip(ss,ww)],np.int32)],False,(0,255,255),4)
V=cv2.resize(V,None,fx=.25,fy=.25,interpolation=3);h=V.shape[0];cv2.imwrite('t1.jpg',V[:h//2]);cv2.imwrite('t2.jpg',V[h//2-30:])
