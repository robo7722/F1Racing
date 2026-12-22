# boden_packen.py : alle Scratchpad/osm/boden_<k>.png (boden.py) -> boden.bin. Je Strecke: Schlüssel, x0, z0, Breite, lauflängenkodierte Klassen (0 Wiese, 1 Schotter, 2 Wald, 3 befestigt)
import glob,os,json,struct,numpy as np
from PIL import Image
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; o=[]
for f in sorted(glob.glob(S+'boden_*.png')):
    k=os.path.basename(f)[6:-4]
    if k in ('yas','mia','bhr','qat','jed','chn'): continue   # Palmen- und Wüstenstrecken nutzen die Karte (noch) nicht
    a=np.asarray(Image.open(f).convert('RGB'))>127; c=(a[...,0]*1+a[...,1]*2+a[...,2]*3).clip(0,3).astype('uint8').ravel(); e=np.flatnonzero(np.diff(c))+1; st=np.r_[0,e]; ln=np.diff(np.r_[st,len(c)]); b=bytearray()
    for v,n in zip(c[st],ln):
        n=int(n)
        while n>0:
            m=min(n,65535)
            if m<64: b.append(int(v)|m<<2)
            else: b+=bytes([int(v)])+struct.pack('<H',m)
            n-=m
    x,z,w=json.load(open(f[:-3]+'json')); kb=k.encode(); o.append(struct.pack('<B',len(kb))+kb+struct.pack('<iiiI',x,z,w,len(b))+bytes(b)); print(k,len(b))
open('boden.bin','wb').write(struct.pack('<I',len(o))+b''.join(o)); print('boden.bin',os.path.getsize('boden.bin'))
