import os,json,math,urllib.request,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
S='/tmp/sil/';I=np.array([[1.00490994,.0287064,5.87526842],[-.02868719,1.00495108,8.26279846]]);J=np.linalg.inv(np.r_[I,[[0,0,1]]])
la,lo=52.06831,-1.02331;z=19;n=2**z*256;mx=111320*math.cos(math.radians(la));my=110574;F=4
x0,z0,w,h=json.load(open(S+'sil_karte.json'))
X,Y=np.meshgrid(x0+np.arange(w)/F,z0+np.arange(h)/F);x=J[0,0]*X+J[0,1]*Y+J[0,2];y=J[1,0]*X+J[1,1]*Y+J[1,2]
U=(lo+x/mx+180)/360*n;V=(1-np.arcsinh(np.tan(np.radians(la-y/my)))/math.pi)/2*n
a,b=int(U.min()//256),int(V.min()//256);c,d=int(U.max()//256),int(V.max()//256);W=np.zeros(((d-b+1)*256,(c-a+1)*256,3),np.uint8);print((c-a+1)*(d-b+1))
def g(t):
    p=S+f'silk25/{t[0]}_{t[1]}.jpg'
    for _ in range(5):
        try:
            if not os.path.exists(p):
                q=urllib.request.urlopen(urllib.request.Request(f'https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/32246/{z}/{t[1]}/{t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=30).read();open(p,'wb').write(q)
            i=cv2.imread(p)
            if i is not None:W[(t[1]-b)*256:(t[1]-b+1)*256,(t[0]-a)*256:(t[0]-a+1)*256]=i;return
        except Exception:pass
with ThreadPoolExecutor(16) as ex:list(ex.map(g,[(i,j) for i in range(a,c+1) for j in range(b,d+1)]))
B=cv2.remap(W,(U-a*256).astype(np.float32),(V-b*256).astype(np.float32),cv2.INTER_CUBIC);cv2.imwrite(S+'sil_karte25.png',B)
cv2.imwrite(S+'k25.jpg',cv2.resize(B,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA))
