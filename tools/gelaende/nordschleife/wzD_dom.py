import wzD_dgm as G,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates
import urllib.request,os
def kachel(t):
    z=f'wzD_dgm/dom_{t[0]}_{t[1]}.npy'
    if os.path.exists(z): return np.load(z)
    f=z[:-3]+'tif'; open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://geobasis-rlp.de/data/dom1/current/tif/dom1_32_{t[0]}_{t[1]}_1_rp_2025.tif',headers={'User-Agent':'elevation-lookup/1.0'}),timeout=90).read()); a=np.array(Image.open(f)).astype(np.float32); os.remove(f); np.save(z,a); return a
def dom(x,z):
    la,lo=G.G2(x,z); E,N=G.utm(la,lo); H=np.full(np.shape(E),np.nan); e=(E//1000).astype(int);n=(N//1000).astype(int)
    for k in set(zip(e.ravel().tolist(),n.ravel().tolist())):
        a=kachel(k); m=(e==k[0])&(n==k[1]); H[m]=a[np.clip((k[1]*1000+1000-N[m]).astype(int),0,999),np.clip((E[m]-k[0]*1000).astype(int),0,999)]
    return H
if __name__=='__main__':
    X,Z=np.meshgrid(np.arange(-720,-600,.25),np.arange(1610,1710,.25)); S=dom(X,Z); H=G.hoehe(X,Z); np.savez('wzD_osm/burg_dom.npz',S=S,H=H); D=S-H; print(D.max(),S.max())
    gz,gx=np.gradient(S,.25); s=np.clip(.55+.5*(gx*.6-gz*-.5)/np.sqrt(1+gx**2+gz**2),0,1); c=np.clip(D/12,0,1); I=Image.fromarray(np.stack([s*255*(.5+.5*c),s*255*(1-.5*c),s*255*(1-c)],-1).astype('uint8')).resize((1920,1600),Image.NEAREST); d=ImageDraw.Draw(I)
    for x in range(-720,-600,4):
        for z in range(1610,1710,4): d.text(((x+720)*16,(z-1610)*16),'%.0f'%(S[int((z-1610)*4),int((x+720)*4)]-640),fill='white')
    for x in range(-720,-600,20): d.text(((x+720)*16,1585),str(x),fill='yellow')
    for z in range(1610,1710,10): d.text((2,(z-1610)*16-12),str(z),fill='yellow')
    I.save('wzD/dom.jpg')
