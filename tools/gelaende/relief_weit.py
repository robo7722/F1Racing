# relief_weit.py <strecke> ... : hängt an das feine Fernrelief (14 km) weitere echte Höhenringe bis rund 43 km an – für Strecken mit fernen Bergen am Horizont (Barcelona: Montseny, Montserrat)
import sys,os,json,math,numpy as np; W=os.getcwd(); S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); arg=sys.argv[1:]; sys.argv=['x','mapzen','0']
import profil as pr, reg as m
p=W+'/relief.json'; u=json.load(open(p,encoding='utf-8'))
for k in arg:
    D,G,St,q=m.reg(k); G=np.array(G,float); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
    for Q,t in St:
        for x in e:
            if len(x['geometry'])==len(Q) and x['tags']==t: Y=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); C.append((np.array(Q)-Y@M0).mean(0))
    T0=np.array(C); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0)
    ll=lambda x,z:((z-t0[1])/M0[1,1]+la0,(x-t0[0])/M0[0,0]+lo0); F=u['fern'][k]; na=F['na']; assert na==288 and len(F['r'])==31
    R=[700*1.222**(i/2) for i in range(31,42)]; pt=lambda i,r: ll(F['x']+math.cos(i/na*2*math.pi)*r,F['z']+math.sin(i/na*2*math.pi)*r)
    H=np.array(pr.hole('mapzen',[pt(i,r) for r in R for i in range(na)]+[pt(i,F['r'][30]) for i in range(0,na,12)]+[ll(*G[0])]),float); n=len(R)*na; h0=H[-1]
    ab=max(abs(H[n+j]-h0-F['d'][30*na+j*12]) for j in range(24)); print(k,'Gegenprobe am alten Rand, max',ab,'m; fehlend',int(np.isnan(H).sum()))
    if ab>3 or np.isnan(H).any(): print(k,'NICHT übernommen'); continue
    v=np.maximum(H[:n]-h0,-h0)   # Meeresboden auf Meereshöhe
    F['r']+=[round(r) for r in R]; F['d']+=[round(float(x)) for x in v]
    for i in range(0,na,12):
        b=max((math.degrees(math.atan2(v[q*na+i],R[q])),round(R[q]),round(float(v[q*na+i]))) for q in range(len(R))); print(round(i/na*360),[round(b[0],1),*b[1:]])
json.dump(u,open(p,'w',encoding='utf-8'),separators=(',',':')); print(os.path.getsize(p))
