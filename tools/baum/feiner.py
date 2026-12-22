# feiner.py: setzt aus den fotografierten Zweigen in baum_farbe/maske feinere Büschel zusammen (gleiche Atlasfelder, kleinere Blätter und Nadeln)
import sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
q,z=sys.argv[1],sys.argv[2]   # Quellordner, Zielordner
F=Image.open(q+'/baum_farbe.jpg').convert('RGB'); M=Image.open(q+'/baum_maske.jpg').convert('L').resize(F.size); s=F.size[0]/2048
rng=np.random.default_rng(5); outF=F.copy(); outM=M.copy()
def wisch(a,r):   # Mittelwert im Quadrat 2r+1 über Summentafel
    p=np.pad(a,r+1,mode='edge').cumsum(0).cumsum(1); n=2*r+1; return (p[n:,n:]-p[:-n,n:]-p[n:,:-n]+p[:-n,:-n])[:a.shape[0],:a.shape[1]]/n/n
def neu(box,sc,n,radial=1.):
    box=[round(v*s) for v in box]; f=F.crop(box); m=M.crop(box); W,H=f.size; a=np.asarray(m)>128; ys,xs=np.where(a)
    umr=np.asarray(m.filter(ImageFilter.GaussianBlur(W*.05)),float)/255
    C=Image.new('RGB',(W,H),tuple(int(v) for v in np.asarray(f)[a].mean(0)*.45)); K=Image.new('L',(W,H),0)
    x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); bw,bh=x1-x0,y1-y0; T=[]
    # nur Zweigspitzen: Randstücke der Aufnahme, Spitze nach oben gedreht
    cx,cy=(x0+x1)/2,(y0+y1)/2
    for wi in range(0,360,24):
        fr=f.rotate(wi,Image.BICUBIC,center=(cx,cy)); mr=m.rotate(wi,Image.BICUBIC,center=(cx,cy)); am=np.asarray(mr)>128; col=am[:,int(cx-bw*.2):int(cx+bw*.2)]; yy=np.where(col.any(1))[0]
        if len(yy)<9: continue
        t0=yy[0]; b=(int(cx-bw*.24),int(t0),int(cx+bw*.24),int(t0+bh*.40)); tm=np.asarray(mr.crop(b),float); hh,ww=tm.shape; Y,X=np.mgrid[0:hh,0:ww]
        weg=np.clip((1-np.abs(X/ww-.5)*2)*5,0,1)*np.clip((1-Y/hh)*3,0,1); n2=rng.random((9,9))*255; n2=np.asarray(Image.fromarray(n2.astype('uint8')).resize((ww,hh),Image.BICUBIC),float)/255
        T.append((fr.crop(b),Image.fromarray((255*((tm/255)*(weg+n2*.7>.95))).astype('uint8'))))
    P=[]
    while len(P)<n:
        x,y=rng.uniform(W*.12,W*.88),rng.uniform(H*.12,H*.86)
        if umr[int(y),int(x)]>.5: P.append((x,y))
    P.sort(key=lambda q:(-np.hypot(q[0]-W/2,(q[1]-H*.42)) if radial==1 else q[1])+rng.uniform(-W*.14,W*.14))
    for i,(x,y) in enumerate(P):
        tf,tm=T[rng.integers(len(T))]; g=rng.uniform(.8,1.25)*sc; gw,gh=max(8,int(tf.size[0]*g)),max(8,int(tf.size[1]*g)); d=np.hypot(x-W/2,y-H*.5)/(W*.5); r=-np.degrees(np.arctan2(x-W/2,H*.62-y))*radial+rng.uniform(-38,38)
        a1=ImageEnhance.Brightness(tf.resize((gw,gh),Image.LANCZOS)).enhance((.92+.36*(1-min(1,d)))*rng.uniform(.8,1.2)*(1.1-.28*y/H)); b1=tm.resize((gw,gh),Image.LANCZOS)
        a1=a1.rotate(r,Image.BICUBIC,expand=True); b1=b1.rotate(r,Image.BICUBIC,expand=True); p=(int(x-a1.size[0]/2),int(y-a1.size[1]/2)); C.paste(a1,p,b1); K.paste(255,p,b1)
    # Rand mit Laubfarbe füllen, damit beim Verkleinern kein heller Saum entsteht
    k=np.asarray(K,float)[...,None]/255; c=np.asarray(C,float); b=c*k; g=k.copy()
    for r in (3,9,30,90):
        bb=np.stack([wisch(b[...,j],r) for j in range(3)],-1); gg=wisch(g[...,0],r)[...,None]
        fill=bb/np.maximum(gg,1e-4); u=(g>0.5)|(gg<.02); b=np.where(u,b,fill); g=np.where(u,g,1.)
    b=np.where(g>.5,b,np.asarray(f)[a].mean(0)*.6); outF.paste(Image.fromarray(np.clip(b,0,255).astype('uint8')),tuple(box[:2])); outM.paste(K,tuple(box[:2])); print(box,'Deckung',round(float((np.asarray(K)>128).mean()),2),'vorher',round(float(a.mean()),2))
neu((20,20,985,940),.5,520); neu((1000,20,2040,990),.5,560); neu((1000,1050,1505,1510),.45,420,.45)
outF.save(z+'/baum_farbe.jpg',quality=88); outM.save(z+'/baum_maske.jpg',quality=88)
