import numpy as np
from scipy.ndimage import uniform_filter1d as uf,gaussian_filter1d as gf,binary_closing,binary_opening
A=np.load('nos_roll4.npy',mmap_mode='r');D=np.load('nos_neu2.npz');N=len(A);n=len(D['hw']);L=20732.3
hw=np.interp(np.arange(N)*n/N,np.arange(n),D['hw']);C=np.array(A[:,140:341]).astype(np.float32);x=np.arange(N)
road=uf(np.median(C[:,95:106].mean(2),1),9)
out={};W={};off={}
for sg,k in((-1,'kl'),(1,'kr')):
  OF=np.arange(-1.5,1.9,.1);R=np.zeros((len(OF),N),np.float32);wlb=None
  for q,o in enumerate(OF):
    c=100+sg*(hw+o)*10;idx=np.clip((c[:,None]+np.arange(-1,2)).round().astype(int),0,200)
    v=np.log(np.take_along_axis(C[...,1]+C[...,2],idx,1).mean(1)+8);v-=uf(v,15,mode='wrap')
    # normierte Korrelation mit Welle
    e2=gf(v*v,10,mode='wrap')+4e-4;P=np.zeros(N)
    for wl in np.arange(3.0,4.7,.2):
      e=np.exp(2j*np.pi*x*.5/wl);z=gf((v*e).real,10,mode='wrap')**2+gf((v*e).imag,10,mode='wrap')**2;P=np.maximum(P,2*z/e2)
    R[q]=P
  out[k]=R.max(0);off[k]=OF[R.argmax(0)];W[k]=(gf(R,4,axis=1)>.45*R.max(0)).sum(0)*.1
np.savez('nos_k3.npz',**{a+'_p':out[a] for a in out},**{a+'_o':off[a] for a in off},**{a+'_w':W[a] for a in W})
if __name__=='__main__':
  for k in out:
    b=out[k];m=binary_opening(binary_closing(b>.38,np.ones(24)),np.ones(16))
    e=np.diff(np.r_[0,m,0].astype(int));r=[(int(a*L/N),int(c*L/N)) for a,c in zip(np.where(e==1)[0],np.where(e==-1)[0])]
    ho=b[m];print(k,len(r),m.mean().round(3),'Lage',np.quantile(off[k][m],[.2,.5,.8]),'Breite',np.quantile(W[k][m],[.2,.5,.8]).round(2));print([x for x in r if 3700<x[0]<9000])
