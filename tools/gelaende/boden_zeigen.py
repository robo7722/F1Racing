# boden_zeigen.py <strecke> x z R ziel.png : Ausschnitt der gepackten Bodenkarte (boden.bin) als Bild
import struct,sys,glob
import numpy as np
from PIL import Image
k,x,z,R,ziel=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5]
p=[f for f in glob.glob('**/boden.bin',recursive=True)][0]; B=open(p,'rb').read(); n=struct.unpack('<I',B[:4])[0]; src=open('tools/gelaende/boden_packen.py',encoding='utf-8').read(); print(p,len(B),n); print(src[-900:])
