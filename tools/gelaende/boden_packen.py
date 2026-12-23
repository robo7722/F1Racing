# boden_packen.py : alle Scratchpad/osm/boden_<k>.png (boden.py) -> boden.bin. Je Strecke: Schlüssel, x0, z0, Breite, lauflängenkodierte Klassen (0 Wiese, 1 Schotter, 2 Wald, 3 befestigt)
import glob,os,json,struct,numpy as np
from PIL import Image
from PIL import ImageDraw
from scipy import ndimage as nd
from shapely.geometry import box,Polygon
from shapely.ops import unary_union
def bauen(c,m):   # befestigte Flächen (Klasse 3): Rauschen weg, dann Umrisse zu Vielecken mit geraden Kanten begradigt – gebaute Flächen haben keine amöbenförmigen Ränder. m = Meter je Bildpunkt
    f=c==3; r=max(1,round(4/m)); k=nd.generate_binary_structure(2,1); f=nd.binary_closing(f,k,r); f=nd.binary_opening(f,k,r)
    def weg(M,A):
        L,n=nd.label(M); g=nd.sum(M,L,range(1,n+1))*m*m; W=np.zeros(n+1,bool); W[1:]=g<A; return M&~W[L]
    f=weg(f,1100); f=~weg(~f,2600); B=[]
    for y in range(f.shape[0]):
        z=np.flatnonzero(np.diff(np.r_[0,f[y].astype(int),0])); B+=[box(a,y,b,y+1) for a,b in zip(z[::2],z[1::2])]
    if not B: return c
    P=unary_union(B); t=7/m; P=P.buffer(t*.55,join_style=2).buffer(-t*1.1,join_style=2).buffer(t*.55,join_style=2).simplify(t); im=Image.new('L',(f.shape[1]*4,f.shape[0]*4)); d=ImageDraw.Draw(im)
    for p in getattr(P,'geoms',[P]):
        if p.geom_type!='Polygon' or p.area*m*m<900: continue
        d.polygon([(x*4,y*4) for x,y in p.exterior.coords],fill=1)
        for h in p.interiors:
            if Polygon(h).area*m*m>1800: d.polygon([(x*4,y*4) for x,y in h.coords],fill=0)
    n=np.asarray(im.resize((f.shape[1],f.shape[0]),Image.BOX if False else Image.NEAREST))>0; o=c.copy(); o[(c==3)&~n]=0; o[n]=3; return o
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; o=[]
import sys
nur=sys.argv[1:]; WUE=('yas','bhr','qat','jed')   # mit Streckennamen: nur diese in der vorhandenen boden.bin ersetzen, alle übrigen bleiben unverändert
if nur:
    d_=open('boden.bin','rb').read(); q_=4
    for _ in range(struct.unpack_from('<I',d_,0)[0]):
        l_=d_[q_]; m_,=struct.unpack_from('<I',d_,q_+1+l_+12); e_=q_+1+l_+16+m_
        if d_[q_+1:q_+1+l_].decode() not in nur: o.append(d_[q_:e_])
        q_=e_
for f in sorted(glob.glob(S+'boden_*.png')):
    k=os.path.basename(f)[6:-4]
    if nur and k not in nur: continue
    if k in ('mia','chn') and k not in nur: continue   # nutzen die Karte (noch) nicht
    a=np.asarray(Image.open(f).convert('RGB'))>127; c=(a[...,0]*1+a[...,1]*2+a[...,2]*3).clip(0,3).astype('uint8'); c=(c if k in WUE else bauen(c,json.load(open(f[:-3]+'json'))[2]/c.shape[0])).ravel(); e=np.flatnonzero(np.diff(c))+1; st=np.r_[0,e]; ln=np.diff(np.r_[st,len(c)]); b=bytearray()
    for v,n in zip(c[st],ln):
        n=int(n)
        while n>0:
            m=min(n,65535)
            if m<64: b.append(int(v)|m<<2)
            else: b+=bytes([int(v)])+struct.pack('<H',m)
            n-=m
    x,z,w=json.load(open(f[:-3]+'json')); kb=k.encode(); o.append(struct.pack('<B',len(kb))+kb+struct.pack('<iiiI',x,z,w,len(b))+bytes(b)); print(k,len(b))
open('boden.bin','wb').write(struct.pack('<I',len(o))+b''.join(o)); print('boden.bin',os.path.getsize('boden.bin'))
