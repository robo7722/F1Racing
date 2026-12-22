# echtes Höhenraster (EU-DEM) rund um den Red Bull Ring in Spielkoordinaten
import sys,os,json,math,numpy as np,time; S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); sys.argv=['x','eudem25m','0']
import profil as pr, reg as m
k='rbr'; D,G,St,q=m.reg(k); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); K=[]
for Q,t in St:
    for x in e:
        if len(x['geometry'])==len(Q) and x['tags']==t: X=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); K.append((X,np.array(Q,float)))
A=np.concatenate([np.c_[c[0],np.ones(len(c[0]))] for c in K]); B=np.concatenate([c[1] for c in K]); M=np.linalg.lstsq(A,B,rcond=None)[0]; I=np.linalg.inv(np.array([[*M[0],0],[*M[1],0],[*M[2],1]])); print('Rest',np.abs(A@M-B).max())
x0,z0,st,nx,nz=-1300,-1100,42,64,55; LL=[(lambda v:(v[1]+la0,v[0]+lo0))(np.array([x0+i*st,z0+j*st,1.])@I) for j in range(nz) for i in range(nx)]
H=pr.hole('eudem25m',LL+[(lambda v:(v[1]+la0,v[0]+lo0))(np.array([*np.array(G[0],float),1.])@I)]); json.dump({'x0':x0,'z0':z0,'st':st,'nx':nx,'nz':nz,'h':(H[:-1]-H[-1]).round(1).tolist()},open('raster_rbr.json','w')); print('fertig',np.isnan(H).sum(),H.min()-H[-1],H.max()-H[-1])
