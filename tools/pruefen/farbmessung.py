import sys,glob,os,numpy as np
from PIL import Image
from collections import defaultdict
def lab(a):
    c=a/255.; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089])
    f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def st(p):
    im=Image.open(p).convert('RGB'); im.thumbnail((400,400)); L=lab(np.asarray(im).astype(float)).reshape(-1,3)
    C=np.hypot(L[:,1],L[:,2]); h=np.degrees(np.arctan2(L[:,2],L[:,1]))%360
    g=(h>90)&(h<170)&(C>10)&(L[:,0]>12); b=(h>215)&(h<300)&(C>6)&(L[:,0]>45)
    m=lambda x,k:np.median(x[k]) if k.sum()>150 else np.nan
    return [*np.percentile(L[:,0],[2,25,50,75,98]),C.mean(),np.percentile(C,95),m(L[:,0],g),m(C,g),m(h,g),m(L[:,0],b),m(C,b),m(h,b)]
K='L2 L25 L50 L75 L98 | Cmit C95 | gruL gruC gruH | himL himC himH'
print('            ',K)
if __name__!="__main__": sys.argv=[""]
R=defaultdict(list)
for k in sys.argv[1:]:
    for t in ('foto','spiel'):
        r=[]
        for p in glob.glob(f'mappe_{k}/{t}*.jpg'):
            if 'luft' in p or 'fotos_' in p: continue
            try:r.append(st(p))
            except Exception as e: print(p,e)
        if r:
            m=np.nanmedian(r,0); R[t].append(m); print(f'{k:6}{t:6}{len(r):3} '+' '.join('%4.0f'%v for v in m))
for t in R: print('ALLE',t,' '.join('%5.1f'%v for v in np.nanmedian(R[t],0)))
