import numpy as np
from PIL import Image,ImageDraw
import nos_k4 as K
from scipy.ndimage import uniform_filter1d as uf,binary_closing,binary_opening
A=K.A;N=K.N;L=K.L;D=np.load('nos_neu2.npz');n=len(D['hw']);old={k:D[k].astype(bool)[(np.arange(N)*n//N)] for k in('kl','kr')}
hw=np.interp(np.arange(N)*n/N,np.arange(n),D['hw'])
al=[];M={}
for k in('kl','kr'):
  sg=-1 if k=='kl' else 1;M[k]=np.zeros(N,bool);Z=K.Z
  for a,c,p,s in K.ber(k):
    i=np.arange(a,c);co=(240+sg*(hw[i]+Z[k+'_o'][i])*10).round().astype(int);v=np.stack([A[j,q-1:q+2].astype(float).mean(0) for j,q in zip(i,co)]);r=v[:,0]/np.maximum(8,v[:,1]);rd=float(np.quantile(r,.8)-np.quantile(r,.2));ov=float(old[k][a:c].mean())
    ok=p>.76 or (p>.5 and ov>.35 and rd>.12) or (p>.6 and rd>.3)
    al.append((k,a,c,p,rd,ov,ok))
    if ok:M[k][a:c]=True
  M[k]=binary_closing(M[k],np.ones(20));print(k,M[k].mean().round(3),old[k].mean().round(3))
np.savez('nos_k6.npz',**M)
u=[r for r in al if .5<r[3]<.86];u.sort(key=lambda r:(r[6],r[3]));print(len(u),sum(r[6] for r in u))
u=[r for r in u if not r[6]][-18:]+[r for r in u if r[6]][:18]
W=Image.new('RGB',(100*18,420*2))
for j,r in enumerate(u):
    k,a,c,p,rd,ov,ok=r;m=(a+c)//2;x0=150 if k=='kl' else 235;cr=np.array(A[max(0,m-60):m+60,x0:x0+95]).astype(float)
    loc=uf(np.median(cr.mean(2),1),9)[:,None,None];cr=np.clip(cr*np.clip(110/np.maximum(8,loc),1,4),0,255).astype(np.uint8)
    im=Image.fromarray(cr).resize((96,400));d=ImageDraw.Draw(im);d.line([(1,200-(m-a)*3.33),(1,200+(c-m)*3.33)],fill=(0,255,0) if ok else (255,60,0),width=4);d.text((4,2),f'{k[1]}{int(m*L/N)}\n{p:.2f} {rd:.2f} {ov:.1f}',fill=(255,255,0));W.paste(im,(j%18*100,j//18*420))
W.save('kr2.jpg')
