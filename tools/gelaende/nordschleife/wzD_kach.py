# Terrarium-Höhenkacheln (AWS, mapzen) -> Höhe je lat/lon
import io,math,numpy as np,urllib.request,os
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
def hoehe(la,lo,z=13):
    n=2**z*256; u=(np.asarray(lo)+180)/360*n-.5; v=(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*n-.5; x0,x1,y0,y1=int(u.min()//256),int((u.max()+1)//256),int(v.min()//256),int((v.max()+1)//256); B=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256))
    def h(t):
        for _ in range(4):
            try: a=np.array(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{t[0]}/{t[1]}.png',headers={'User-Agent':'elevation-lookup/1.0'}),timeout=30).read())).convert('RGB'),float); return t,a[...,0]*256+a[...,1]+a[...,2]/256-32768
            except Exception as e: x=e
        raise x
    with ThreadPoolExecutor(6) as ex:
        for t,a in ex.map(h,[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]): B[(t[1]-y0)*256:(t[1]-y0+1)*256,(t[0]-x0)*256:(t[0]-x0+1)*256]=a
    from scipy.ndimage import map_coordinates
    return map_coordinates(B,[v-y0*256,u-x0*256],order=1)
