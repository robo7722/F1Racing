import wzD_reg as R,math,os,urllib.request,numpy as np,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
O='wzD_dgm/'
def utm(la,lo):
    a=6378137.;f=1/298.257222101;k0=.9996;e2=f*(2-f);ep=e2/(1-e2);p=np.radians(la);l=np.radians(np.asarray(lo)-9);N=a/np.sqrt(1-e2*np.sin(p)**2);T=np.tan(p)**2;C=ep*np.cos(p)**2;A=np.cos(p)*l
    M=a*((1-e2/4-3*e2**2/64-5*e2**3/256)*p-(3*e2/8+3*e2**2/32+45*e2**3/1024)*np.sin(2*p)+(15*e2**2/256+45*e2**3/1024)*np.sin(4*p)-35*e2**3/3072*np.sin(6*p))
    return k0*N*(A+(1-T+C)*A**3/6+(5-18*T+T*T+72*C-58*ep)*A**5/120)+500000,k0*(M+N*np.tan(p)*(A*A/2+(5-T+9*C+4*C*C)*A**4/24+(61-58*T+T*T+600*C-330*ep)*A**6/720))
def kachel(t):
    e,n=t; z=O+f'{e}_{n}.npy'
    if os.path.exists(z): return np.load(z)
    f=O+f'{e}_{n}.tif'
    for v in range(3):
        try:
            open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://geobasis-rlp.de/data/dgm1/current/tif/dgm1_32_{e}_{n}_1_rp_2025.tif',headers={'User-Agent':'elevation-lookup/1.0'}),timeout=60).read()); break
        except Exception as x: err=x
    else: print(t,err,flush=True); return None
    Image.MAX_IMAGE_PIXELS=None; a=np.array(Image.open(f)).astype(np.float32); os.remove(f); np.save(z,a); return a
def hoehe(x,z,st=1):
    la,lo=G2(x,z); E,N=utm(la,lo); e=(E//1000).astype(int); n=(N//1000).astype(int); H=np.full(np.shape(E),np.nan); K=sorted(set(zip(e.ravel().tolist(),n.ravel().tolist())))
    with ThreadPoolExecutor(6) as ex: D=dict(zip(K,ex.map(kachel,K)))
    for k,a in D.items():
        if a is None: continue
        m=(e==k[0])&(n==k[1]); w=a.shape[1]; s=1000/w; c=np.clip(((E[m]-k[0]*1000)/s).astype(int),0,w-1); r=np.clip(((k[1]*1000+1000-N[m])/s).astype(int),0,a.shape[0]-1); H[m]=a[r,c]
    H[(H<-50)|(H>2000)]=np.nan; return H
P,LL,G2,Q=R.fit()
if __name__=='__main__':
    X=np.array([-658.,-690,-625,-678,3566,-284]);Z=np.array([1662.,1632,1686,1675,-2608,2079]); print(hoehe(X,Z)); print(kachel((354,5579)).shape if os.path.exists(O+'354_5579.npy') else os.listdir(O))
