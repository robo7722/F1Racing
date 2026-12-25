import numpy as np
from scipy.ndimage import binary_closing,binary_opening
from PIL import Image,ImageDraw
A=np.load('nos_roll4.npy',mmap_mode='r');Z=np.load('nos_k3.npz');N=len(A);L=20732.3
def ber(k):
  b=Z[k+'_p'];m=binary_opening(binary_closing(b>.38,np.ones(24)),np.ones(16));e=np.diff(np.r_[0,m,0].astype(int));o=[]
  for a,c in zip(np.where(e==1)[0],np.where(e==-1)[0]): o.append((a,c,float(b[a:c].max()),float(np.std(Z[k+'_o'][a:c]))))
  return o
if __name__=='__main__':
  al=[(k,)+r for k in('kl','kr') for r in ber(k)]
  h=lambda r:(r[2]-r[1])*L/N
  sh=[r for r in al if h(r)<34]; print(len(al),len(sh))
  W=Image.new('RGB',(100*18,420*2))
  for j,r in enumerate(sorted(sh,key=lambda r:r[3])[::max(1,len(sh)//36)][:36]):
    k,a,c,p,s=r;m=(a+c)//2;x0=150 if k=='kl' else 240;cr=np.array(A[max(0,m-60):m+60,x0:x0+95][:120]).astype(float)
    if k=='kr':cr=np.array(A[max(0,m-60):m+60,235:330]).astype(float)
    cr=np.clip(cr*min(4,110/max(8,np.median(cr))),0,255).astype(np.uint8)
    im=Image.fromarray(cr).resize((96,400));d=ImageDraw.Draw(im);d.line([(1,200-(m-a)*3.33),(1,200+(c-m)*3.33)],fill=(255,255,0),width=3);d.text((4,2),f'{k[1]}{int(m*L/N)} {p:.2f} {s:.2f}',fill=(255,255,0));W.paste(im,(j%18*100,j//18*420))
  W.save('kr2.jpg')
