import numpy as np
import nos_k4 as K
from scipy.ndimage import binary_closing
M=dict(np.load('nos_k6.npz'));N=K.N;L=K.L
for k,m in(('kr',7087),('kr',14762),('kl',4930),('kl',5088),('kr',13522)):
  for a,c,p,s in K.ber(k):
    if abs((a+c)/2*L/N-m)<4:M[k][a:c]=True;print('dazu',k,m)
from scipy.ndimage import gaussian_filter1d as gf,uniform_filter1d as uf,binary_opening
D=np.load('nos_neu2.npz');n=len(D['hw']);T=[];hw=np.interp(np.arange(N)*n/N,np.arange(n),D['hw'])
def kurz(k):
  # Hell-Dunkel-Hub der Felder im kurzen Fenster, entlang der gefundenen Lage
  sg=-1 if k=='kl' else 1;C=K.A[:,140:341].astype(np.float32);o=np.zeros(N)
  best=np.zeros(N)
  for of in np.arange(-1.2,1.6,.15):
    c=100+sg*(hw+of)*10;ix=np.clip((c[:,None]+np.arange(-2,3)).round().astype(int),0,200);v=np.log(np.take_along_axis(C[...,1]+C[...,2],ix,1).mean(1)+8);v-=uf(v,11)
    a=np.zeros(N)
    for wl in(3.3,3.7,4.1):
      e=np.exp(2j*np.pi*np.arange(N)*.5/wl);a=np.maximum(a,np.hypot(gf((v*e).real,3.2),gf((v*e).imag,3.2)))
    best=np.maximum(best,a)
  return best
for k in('kl','kr'):
  m=binary_closing(M[k],np.ones(16));Q=kurz(k);e=np.diff(np.r_[0,m,0].astype(int))
  for a,c in zip(np.where(e==1)[0],np.where(e==-1)[0]):
    g=np.where(Q[a:c]>.5*np.quantile(Q[a:c],.7))[0]
    # laengster Block, Luecken bis 12 m erlaubt
    sp=np.split(g,np.where(np.diff(g)>24)[0]+1);sp=[z for z in sp if z[-1]-z[0]>=16] or [g];m[a:c]=False
    for z in sp:m[a+z[0]:a+z[-1]+1]=True
  M[k]=m;e=np.diff(np.r_[0,m,0].astype(int));r=[]
  for a,c in zip(np.where(e==1)[0],np.where(e==-1)[0]):
    if (c-a)*L/N>=10:r.append([int(round(a*L/N)),int(round(c*L/N))])
  T.append(r);print(k,len(r),r[:9])
np.savez('nos_k7.npz',**M);open('nos_kerbtab.txt','w').write(str(T).replace(' ',''));print(n,len(str(T)))
from PIL import Image,ImageDraw
W=Image.new('RGB',(290*6,960))
for q,a in enumerate((7230,7350,7470,8000,11000,13480)):
    i=int(a/L*N);c=np.array(K.A[i:i+240,170:311]).astype(float);loc=np.median(c.mean(2),1)[:,None,None];c=np.clip(c*np.clip(110/np.maximum(8,loc),1,4),0,255).astype(np.uint8)
    im=Image.fromarray(c).resize((282,960));d=ImageDraw.Draw(im);d.text((5,5),str(a),fill=(255,255,0))
    for k,x in(('kl',1),('kr',280)):
      for j in range(240):
        if M[k][i+j]:d.line([(x,j*4),(x,j*4+4)],fill=(0,255,0),width=5)
    W.paste(im,(290*q,0))
W.save('kr1.jpg')
