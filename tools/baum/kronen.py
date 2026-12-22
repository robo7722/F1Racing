# kronen.py <kiefer.png> kiefer : vier Kiefernäste in das Feld „tuft“
# kronen.py <laub.png mit Alpha, 2x2 Aststücke>: setzt acht Kronenstücke (4 Arten, je zwei Fassungen) in die oberen Felder von textures/baum_farbe/maske.jpg
import sys,numpy as np
from PIL import Image,ImageFilter,ImageOps
Q=Image.open(sys.argv[1]).convert('RGBA'); F=Image.open('textures/baum_farbe.jpg').convert('RGB'); M=Image.open('textures/baum_maske.jpg').convert('L'); W=F.size[0]; K=len(sys.argv)>2; c=W//8 if K else W//4; X0,Y0=(W//2,W//2) if K else (0,0)
R=(X0,Y0,X0+W//4,Y0+W//4) if K else (0,0,W,W//2); alt=np.asarray(F.crop(R),float); am=np.asarray(M.crop(R))>200; ziel=alt[am].mean(0); print('Mittel alt',ziel.round())
h=Q.size[0]//2; k=0
for t in range(4 if K else 8):
    i=t%4; T=Q.crop((i%2*h,i//2*h,i%2*h+h,i//2*h+h)); T=T.crop(T.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
    if t>3: T=ImageOps.mirror(T).rotate((-14,11,17,-9)[i],Image.BICUBIC,expand=True); T=T.crop(T.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
    r=min((c-8)/T.size[0],(c-8)/T.size[1]); sx=(c-8)/T.size[0]; sy=(c-8)/T.size[1]; sx=min(sx,r*1.18); sy=min(sy,r*1.18); T=T.resize((int(T.size[0]*sx),int(T.size[1]*sy)),Image.LANCZOS)
    B=Image.new('RGBA',(c,c)); B.paste(T,((c-T.size[0])//2,(c-T.size[1])//2)); a=np.asarray(B,float); al=a[...,3:]/255; rgb=a[...,:3]
    # Farbe unter durchsichtigen Bildpunkten aus der Nachbarschaft auffüllen (kein heller Rand)
    fill=rgb*al; g=al.copy(); acc=fill.copy(); wt=g.copy()
    for s in (2,5,12,40,120):
        f2=np.stack([np.asarray(Image.fromarray(np.clip(fill[...,j],0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(s)),float) for j in range(3)],-1); g2=np.asarray(Image.fromarray((g[...,0]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(s)),float)[...,None]/255; e=(1-np.clip(wt,0,1)); n=np.where(g2>.004,f2/np.maximum(g2,.004),0); acc+=n*e*np.clip(g2*20,0,1); wt+=e*np.clip(g2*20,0,1)
    m=al[...,0]>.8; mi=rgb[m].mean(0); rgb=np.where(al>.85,rgb,.3*acc/np.maximum(wt,.01)+.7*mi*.88)   # Rand in der mittleren Laubfarbe: kein heller Saum
    rgb=rgb*(0.55*(ziel.mean()/mi.mean())+0.45*ziel/mi)*(1 if t<4 else 1.06)
    x,y=(X0+(t%2)*c,Y0+(t//2)*c) if K else ((t%4)*c,(t//4)*c); F.paste(Image.fromarray(np.clip(rgb,0,255).astype('uint8')),(x,y)); M.paste(Image.fromarray((np.clip((al[...,0]-.12)/.7,0,1)*255).astype('uint8')),(x,y)); print(t,'Deckung',round(float((al[...,0]>.5).mean()),2))
F.save('textures/baum_farbe.jpg',quality=90); M.save('textures/baum_maske.jpg',quality=88)
