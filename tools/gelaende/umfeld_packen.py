# umfeld_<strecke>.json (umfeld.py) -> umfeld.json fürs Spiel: Gebäude [x,z,Winkel,Länge,Breite] und Wege [Breite,[Punkte]]
import json,math,sys,numpy as np
S=sys.argv[1]; out=json.load(open('umfeld.json'))   # vorhandene Strecken bleiben, genannte werden ersetzt
def rect(P):
    P=np.array(P); P=P[:-1] if np.allclose(P[0],P[-1]) else P; best=None
    for a,b in zip(P,np.roll(P,-1,0)):
        w=math.atan2(*(b-a)[::-1]); c,s=math.cos(-w),math.sin(-w); Q=P@np.array([[c,-s],[s,c]]).T; lo,hi=Q.min(0),Q.max(0); f=np.prod(hi-lo)
        if best is None or f<best[0]: best=(f,w,(lo+hi)/2,hi-lo)
    f,w,c0,sz=best; c,s=math.cos(w),math.sin(w); m=np.array([[c,-s],[s,c]])@c0
    if sz[0]<sz[1]: w+=math.pi/2; sz=sz[::-1]
    return [round(float(m[0]),1),round(float(m[1]),1),round(w,3),round(float(sz[0]),1),round(float(sz[1]),1)]
WEG=('Box','Boxes','Palazzina Box','Pitgebouw','Stand F1','Hungaroring','Hoofdtribune','Graderia principal')
for k in sys.argv[2:]:
    U=json.load(open(f'{S}/umfeld_{k}.json')); G=[]; W=[]; DD=[]
    for n,b,h,d,P in sorted(U['geb'],key=lambda g:g[3]):
        if b=='grandstand' or n in WEG or n.startswith(('Tribun','Grandstand','Graderia')) or 'Grandstand' in n or 'otel' in n and k=='yas' or n in ('Media Center','Control Tower','Ferrari World') or d<(58 if k=='rbr' else 24) or d>(900 if k=='rbr' else 620): continue
        r=rect(P); ar=r[3]*r[4]
        if ar<26 or (k=='rbr' and math.hypot(r[0]+74,r[1]-14)<30): continue
        G.append(r); DD.append(d)
    for t,sf,d,P in sorted(U['weg'],key=lambda w:w[2]):
        if d>(520 if k=='rbr' else 380) or (k!='rbr' and t in('footway','path') and d>160): continue
        P=[P[0]]+[p for a,p in zip(P,P[1:]) if math.hypot(p[0]-a[0],p[1]-a[1])>2.5]
        if len(P)>1: W.append([{'footway':2,'path':1.6,'track':2.8,'service':4}.get(t,5.5),[[round(x) for x in p] for p in P]])
    MX=420 if len(G)>700 else 300; out[k]={'g':G[:MX],'w':W[:260],'r':int(min(450,DD[MX-1] if len(G)>MX else 450))}; print(k,len(G),len(W))
json.dump(out,open('umfeld.json','w'),separators=(',',':'))
