import sys;sys.argv=[sys.argv[0]]+sys.argv[1:]
from opt import *
from opt import _w
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Ro
G=json.load(open(S+'faust_g.json'))
GW=float(__import__("os").environ.get("GW",".15"))
def lauf(a,frei=1):
    L=lade(a);g=np.array(G[a]);h=.002
    # Hand x>0 (Seite 1) als Feld
    A=np.array(L[0]['H'][1]).reshape(-1,3);B=np.array(L[1]['H'][1]).reshape(-1,3);R1,t1,e=starr(A,B)
    A0=np.array(L[0]['H'][0]).reshape(-1,3);B0=np.array(L[1]['H'][0]).reshape(-1,3);R0,t0,_=starr(A0,B0)
    tri=e.reshape(-1,3).all(1);T=A.reshape(-1,3,3)[tri];lo=T.min((0,1))-.012;hi=T.max((0,1))+.012;n=np.ceil((hi-lo)/h).astype(int)+1
    gr=np.stack(np.meshgrid(*[lo[i]+h*np.arange(n[i]) for i in range(3)],indexing='ij'),-1).reshape(-1,3)
    d,_=cKDTree(punkte(T,.0012)).query(gr);
    ins=np.abs(_w(gr[::1],T.astype(np.float64)))>.5
    F=np.where(ins,d,-d).reshape(n)   # >0 innen
    def feld(P):return map_coordinates(F,((P-lo)/h).T,order=1,mode='constant',cval=-.02)
    M=np.diag([-1.,1,1]);obs=[]   # (Punkte im Ruherahmen der Hand 1, Name)
    ra=.085
    for st,(L_,Rs) in enumerate(zip(L,((None,None),((R0,t0),(R1,t1))))):
        for s in (0,1):
            for m in L_['M']:
                P=punkte(np.array(m['T']).reshape(-1,3,3),.003)
                if st: R,t=Rs[s];P=(P-t)@R
                if s==0:P=P@M
                k=((P>lo-.02)&(P<hi+.02)).all(1)
                if k.sum():
                    P=P[k]; P=P[::len(P)//5000+1]; obs.append((st,s,m['n'] or m['mat'] or m['par'] or str(m['id']),P))
    P=np.concatenate([o[3] for o in obs]);W=np.concatenate([np.full(len(o[3]),1.) for o in obs])
    print(a,'Punkte',len(P),'Raster',n)
    def tr(x,P):R=Ro.from_rotvec(x[3:]).as_matrix();return (P-g-x[:3])@R+g
    def cost(y):
        x=y*np.array([.01]*3+[.1]*3);d=np.clip(feld(tr(x,P))-.0004,0,None)*1000
        return (d**2).sum()/200+(d.max()**2)*.5+ GW*((y[:3]/.6)**2).sum()+.15*((y[3:]/2.5)**2).sum()
    def ber(x):
        for o in obs:
            d=feld(tr(x,o[3]))*1000
            if d.max()>.8:j=d.argmax();print('  ',o[0],o[1],o[2][:24].ljust(24),int((d>.8).sum()),'%.1f'%d.max(),o[3][j].round(3))
    print(' vorher %.1f'%cost(np.zeros(6)));
    best=None;r=np.random.default_rng(0)
    for k in range(10 if frei else 0):
        y0=np.zeros(6) if k==0 else r.normal(0,1,6)*np.array([.6,.6,.6,1.8,1.2,1.8])
        q=minimize(cost,y0,method='Powell',options=dict(maxiter=12,xtol=.01,ftol=.002))
        if best is None or q.fun<best.fun:best=q
    x=best.x*np.array([.01]*3+[.1]*3);print(' nachher %.1f'%best.fun,'u',x[:3].round(4).tolist(),'w',x[3:].round(3).tolist());ber(x)
if __name__=='__main__':
    for a in sys.argv[1:]:lauf(a)
