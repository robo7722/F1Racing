# ahn_duene_zan.py <Zwischenordner>: Höhen der Düne hinter der Schlusskurve von Zandvoort (AHN, PDOK, CC0) für ZAN_DUENE in index.html (Ausgabe: dm-Werte)
import sys,json,math,numpy as np,tifffile,urllib.request,os
from scipy import ndimage as nd
from pyproj import Transformer
A=Transformer.from_crs(4326,28992,always_xy=True); mz=111194.93; mx=mz*math.cos(math.radians(52.3884))
rd=lambda x,z:A.transform(4.5405+np.asarray(x,float)/mx,52.3884-np.asarray(z,float)/mz)
S=sys.argv[1].rstrip('/')+'/'
E0,E1,N0,N1=96900,97700,488000,488900
f=S+'d.tif'
if not os.path.exists(f):
  open(f,'wb').write(urllib.request.urlopen(f"https://service.pdok.nl/rws/ahn/wcs/v1_0?SERVICE=WCS&VERSION=2.0.1&REQUEST=GetCoverage&COVERAGEID=dtm_05m&FORMAT=image/tiff&SUBSET=x({E0},{E1})&SUBSET=y({N0},{N1})&SCALESIZE=x({E1-E0}),y({N1-N0})",timeout=100).read())
a=tifffile.imread(f).astype(float); a[np.abs(a)>1000]=np.nan
i=nd.distance_transform_edt(np.isnan(a),return_distances=False,return_indices=True); a=a[tuple(i)]
def an(x,z):
  e,n=rd(x,z); return nd.map_coordinates(a,[N1-n-.5,e-E0-.5],order=1,mode='nearest')
x0,z0,c,w,h=-200,180,8,30,41
a=nd.gaussian_filter(a,2.2)
X,Z=np.meshgrid(x0+c*np.arange(w),z0+c*np.arange(h)); g=an(X,Z)
D=','.join(str(int(round(v*10))) for v in g.ravel())
print(D)
