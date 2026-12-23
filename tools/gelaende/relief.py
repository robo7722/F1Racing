# relief.py <strecke> ... : echtes Fernrelief (Polarnetz 96 Winkel x 16 Ringe, 700 m bis ~14 km) und auf Wunsch Nahraster (strecke:nah) in Spielkoordinaten
import sys,os,json,math,numpy as np; S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); arg=sys.argv[1:]; sys.argv=['x','mapzen','0']
import profil as pr, reg as m
for a in arg:
    k,_,nah=a.partition(':'); fein=nah=='fein'; nah='' if fein else nah   # strecke:fein = Fernrelief mit 288 Winkeln x 31 Ringen (echte Grate statt runder Kuppen), Datei fein_<strecke>.json
    try:
        D,G,St,q=m.reg(k); G=np.array(G,float); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
        for Q,t in St:
            for x in e:
                if len(x['geometry'])==len(Q) and x['tags']==t: Y=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); C.append((Y,np.array(Q,float),(np.array(Q)-Y@M0).mean(0)))
        T0=np.array([c[2] for c in C]); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0)
        ll=lambda x,z:((z-t0[1])/M0[1,1]+la0,(x-t0[0])/M0[0,0]+lo0); c=(G.min(0)+G.max(0))/2; H0=None
        if nah:
            lo,hi=G.min(0)-650,G.max(0)+650; st=45; nx,nz=[int(math.ceil((hi[i]-lo[i])/st))+1 for i in (0,1)]; H=pr.hole('eudem25m',[ll(lo[0]+i*st,lo[1]+j*st) for j in range(nz) for i in range(nx)]+[ll(*G[0])]); H=np.where(np.isnan(np.array(H,float)),0,np.array(H,float)); json.dump({'x0':round(float(lo[0])),'z0':round(float(lo[1])),'c':st,'w':nx,'h':nz,'d':[round(float(v)*10) for v in H[:-1]-H[-1]]},open(f'nah_{k}.json','w')); print(k,'nah',nx,nz,round(float(np.nanmin(H)-H[-1])),round(float(np.nanmax(H)-H[-1])),flush=True)
        else:
            na,R=(288,[700*1.222**(i/2) for i in range(31)]) if fein else (96,[700*1.222**i for i in range(16)]); H=pr.hole('mapzen',[ll(c[0]+math.cos(i/na*2*math.pi)*r,c[1]+math.sin(i/na*2*math.pi)*r) for r in R for i in range(na)]+[ll(*G[0])]); json.dump({'m_hinweis':'Meereshoehe relativ (Feld m) bei Kuestenstrecken von Hand setzen','x':round(float(c[0])),'z':round(float(c[1])),'na':na,'r':[round(r) for r in R],'d':[round(float(v)) for v in H[:-1]-H[-1]]},open(f'{"fein" if fein else "fern"}_{k}.json','w')); print(k,'fern',round(float(np.nanmin(H)-H[-1])),round(float(np.nanmax(H)-H[-1])),flush=True)
    except Exception as x: print(k,'Fehler',repr(x)[:160],flush=True)
