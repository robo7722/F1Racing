import sys,glob,numpy as np
from PIL import Image
D=sys.argv[1]
for f in glob.glob(D+'/*0.png'):
    a=np.asarray(Image.open(f).convert('RGB')).astype(float);b=np.asarray(Image.open(f[:-5]+'1.png').convert('RGB')).astype(float)
    al=np.clip(1-(b-a).mean(2)/255,0,1);rgb=np.where(al[...,None]>.004,a/np.maximum(al[...,None],.004),0).clip(0,255)
    im=Image.fromarray(np.dstack([rgb,al*255]).astype('uint8'),'RGBA');bb=Image.fromarray(((al>.03)*255).astype('uint8')).getbbox()
    if bb: im=im.crop(bb)
    im.save(f[:-5]+'.png');print(f.split('/')[-1],bb,al.max())
