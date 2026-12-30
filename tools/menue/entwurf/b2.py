import sys
from PIL import Image
n=sys.argv[3:];c=int(sys.argv[2]);w=int(1500/c)-4;ims=[Image.open(f'entwurf/n_{i}.png').convert('RGB') for i in n];ims=[i.resize((w,int(i.height*w/i.width)),Image.LANCZOS) for i in ims]
h=max(i.height for i in ims);s=Image.new('RGB',((w+4)*c,(h+4)*-(-len(n)//c)))
for k,i in enumerate(ims):s.paste(i,(k%c*(w+4),k//c*(h+4)))
s.save(sys.argv[1])
