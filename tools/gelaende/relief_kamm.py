# relief_kamm.py <strecke>: Kammlinie der fernen Ringe (> 14 km) nachschärfen. Zwischen zwei Höhenringen liegen dort 1,5-4 km, schmale Grate (Tibidabo bei Barcelona) fielen durch.
# Jeder Ringwert wird durch den echten Messpunkt mit dem größten Blickwinkel im halben Ringabstand davor und dahinter ersetzt (Höhe auf den Ringradius umgerechnet).
import sys,os,json,math,numpy as np; W=os.getcwd(); S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); arg=sys.argv[1:]; sys.argv=['x','mapzen','0']
import profil as pr, reg as m
p=W+'/relief.json'; u=json.load(open(p,encoding='utf-8'))
for k in arg:
    D,G,St,q=m.reg(k); G=np.array(G,float); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
    for Q,t in St:
        for x in e:
            if len(x['geometry'])==len(Q) and x['tags']==t: Y=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); C.append((np.array(Q)-Y@M0).mean(0))
    T0=np.array(C); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0)
    ll=lambda x,z:((z-t0[1])/M0[1,1]+la0,(x-t0[0])/M0[0,0]+lo0); F=u['fern'][k]; na=F['na']; R=F['r']; nr=len(R); pt=lambda i,r: ll(F['x']+math.cos(i/na*2*math.pi)*r,F['z']+math.sin(i/na*2*math.pi)*r)
    Z=[j for j in range(nr) if 14500<R[j]<27000]; P=[]; I=[]
    for j in Z:
        for f in (-.42,-.21,.21,.42):
            r=R[j]+f*(R[j+1]-R[j] if f>0 else R[j]-R[j-1])
            for i in range(na): P.append(pt(i,r)); I.append((j,i,r))
    H=np.array(pr.hole('mapzen',P+[pt(i,R[Z[0]]) for i in range(0,na,12)]+[ll(*G[0])]),float); h0=H[-1]; H=np.maximum(H,0); n=len(P)   # Meeresboden auf Meereshöhe
    ab=max(abs(H[n+a]-h0-F['d'][Z[0]*na+a*12]) for a in range(24)); print(k,'Gegenprobe',ab,'m; fehlend',int(np.isnan(H).sum()))
    if ab>3 or np.isnan(H).any(): print('NICHT übernommen'); continue
    v=0
    for (j,i,r),h in zip(I,H):
        x=round((h-h0)/r*R[j])
        if x>F['d'][j*na+i]: F['d'][j*na+i]=x; v+=1
    print(v,'Werte angehoben'); 
    for i in range(80,125,3): print(round(i*360/na),max((round(math.degrees(math.atan2(F['d'][q*na+i],R[q])),2),R[q]) for q in range(nr)),end=' | ')
json.dump(u,open(p,'w',encoding='utf-8'),separators=(',',':')); print(os.path.getsize(p))
