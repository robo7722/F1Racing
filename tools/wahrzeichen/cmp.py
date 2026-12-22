# Foto und Spielbild gleicher Kamera nebeneinander: python wzA_cmp.py key name foto [name foto …] -> wzA_cmp/<key>_<name>.jpg
import sys,os
from PIL import Image
k=sys.argv[1]; os.makedirs('wzA_cmp',exist_ok=True)
for n,f in zip(sys.argv[2::2],sys.argv[3::2]):
    a=Image.open(f'wzA_foto/{f}.jpg').convert('RGB').crop((0,0,1500,1000)); b=Image.open(f'wzA/{k}/{k}_P{n}.jpg').convert('RGB'); h=b.size[1]; w=min(b.size[0],int(h*1.5)); b=b.crop(((b.size[0]-w)//2,0,(b.size[0]+w)//2,h)); H=600
    o=Image.new('RGB',(1810,H)); o.paste(a.resize((900,H)),(0,0)); o.paste(b.resize((900,H)),(910,0)); o.save(f'wzA_cmp/{k}_{n}.jpg',quality=88)
