# boden_mischen.py basis unser fremd ziel : gepackte Bodenkarten (boden.bin) streckenweise zusammenführen; geändert in beiden = unser Stand gewinnt, mit Meldung
import sys,struct
def lies(p):
    d=open(p,'rb').read(); n,=struct.unpack_from('<I',d,0); o=4; E={}
    for _ in range(n):
        l=d[o]; k=d[o+1:o+1+l].decode(); a=o; o+=1+l; b,=struct.unpack_from('<I',d,o+12); o+=16+b; E[k]=d[a:o]
    assert o==len(d),(o,len(d)); return E
B,U,F=[lies(p) for p in sys.argv[1:4]]; Z={}
for k in sorted(set(U)|set(F)):
    u,f,b=U.get(k),F.get(k),B.get(k)
    if u==f: Z[k]=u; w='gleich'
    elif u==b: Z[k]=f; w='fremd'
    elif f==b: Z[k]=u; w='unser'
    else: Z[k]=u; w='BEIDE GEÄNDERT -> unser'
    if Z[k] is None: del Z[k]
    if w!='gleich': print(k,w,len(Z.get(k,b'')))
open(sys.argv[4],'wb').write(struct.pack('<I',len(Z))+b''.join(Z.values())); print('Strecken',len(Z))
