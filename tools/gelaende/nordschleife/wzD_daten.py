# Baut alle Messdaten für die Nordschleife: Höhenfeld, Feinraster, Bäume (DOM-DGM), Mauern, Häuser, Wege, Fernrelief
import wzD_dgm as G,wzD_dom as O,wzD_kach as K,wzD_reg as R,numpy as np,json,base64,math,os,re
from scipy.ndimage import map_coordinates,gaussian_filter,maximum_filter
from scipy.spatial import cKDTree
C0=517.05; P,ll,g2,_=R.fit(); b64=lambda a:base64.b64encode(np.asarray(a,'<i2').tobytes()).decode()
t=open(R.I,encoding='utf-8').read(); i=t.index('"ns-1927":{',t.index('const TRACK_HD')); el=np.array(json.loads(re.search(r'"el":\s*(\[[^\]]*\])',t[i:i+900000]).group(1)),float); T=cKDTree(P); D={}
ss=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
# --- 1 großes Höhenfeld 40 m, deckt die ganze Bodenfläche ab; auf der Strecke genau das Streckenprofil
c=40; w=h=275; x0,z0=40-137*c,277-137*c; X,Z=np.meshgrid(x0+np.arange(w)*c,z0+np.arange(h)*c)
f=np.load('wzD_osm/feld.npz'); F=gaussian_filter(f['H'],2.0); ix,iz=(X+4448)/8,(Z+3552)/8; A=map_coordinates(F,[iz,ix],order=1,mode='nearest'); rand=np.minimum(np.minimum(ix,F.shape[1]-1-ix),np.minimum(iz,F.shape[0]-1-iz))*8
la,lo=g2(X,Z); B=K.hoehe(la,lo,13); print('Kachel-DGM Rand',np.median((B-A)[rand>50]),np.std((B-A)[rand>50])); B-=4.5; A=B+(A-B)*ss(rand/500)
A-=C0; d,j=T.query(np.stack([X,Z],-1)); A=el[j]*(1-ss((d-25)/45))+A*ss((d-25)/45); D['hfld']={'x0':x0,'z0':z0,'c':c,'w':w,'h':h,'b64':b64(np.round(A*4))}; print('Feld',A.min(),A.max())
# --- 2 Feinraster (1/20 m): Berg und Dorf 10 m, Burg 2 m, Hohe Acht 4 m
def fein(x0,z0,c,w,h,s):
    n=max(1,int(c//2)); H=0
    for a in range(n):
        for b in range(n): xx,zz=np.meshgrid(x0+np.arange(w)*c+(a-(n-1)/2)*c/n*.8,z0+np.arange(h)*c+(b-(n-1)/2)*c/n*.8); H=H+G.hoehe(xx,zz)/n/n
    H=H-C0; return {'x0':x0,'z0':z0,'c':c,'w':w,'h':h,'b64':b64(np.round(H*20))},H
D['fein']=[]
for a in((-1000,1380,10,57,83,0),(-730,1590,2,71,71,0),(3466,-2708,4,51,51,0)): q,H=fein(*a); D['fein'].append(q); print('fein',a,H.min().round(1),H.max().round(1))
# --- 3 Häuser: OSM-Grundriss, Lage am Oberflächenmodell nachgezogen, First aus dem DOM
E=json.load(open(R.O+'burg.json'))['elements']; geo=lambda e:ll([p['lat'] for p in e['geometry']],[p['lon'] for p in e['geometry']])
def rect(P):
    P=P[:-1] if np.allclose(P[0],P[-1]) else P; best=None
    for a,b in zip(P,np.roll(P,-1,0)):
        w=math.atan2(*(b-a)[::-1]); c,s=math.cos(-w),math.sin(-w); Q=P@np.array([[c,-s],[s,c]]).T; l,u=Q.min(0),Q.max(0); f=np.prod(u-l)
        if best is None or f<best[0]: best=(f,w,(l+u)/2,u-l)
    f,w,c0,sz=best; c,s=math.cos(w),math.sin(w); m=np.array([[c,-s],[s,c]])@c0
    if sz[0]<sz[1]: w+=math.pi/2; sz=sz[::-1]
    return m[0],m[1],w,sz[0],sz[1]
chm=lambda x,z:O.dom(x,z)-G.hoehe(x,z)
H=[]
for e in E:
    k=e.get('tags',{})
    if 'building' in k and 'geometry' in e and 'castle:tower' not in k:
        r=rect(geo(e))
        if r[3]*r[4]>22 and -1000<r[0]<-440 and 1400<r[1]<2240 and math.hypot(r[0]+645,r[1]-1656)>25 and T.query(r[:2])[0]>45: H.append(r)
def probe(r,dx,dz,n=6):
    u,v=np.meshgrid(np.linspace(-.46,.46,n)*r[3],np.linspace(-.46,.46,n)*r[4]); c,s=math.cos(r[2]),math.sin(r[2]); return chm(r[0]+dx+u*c-v*s,r[1]+dz+u*s+v*c)
best=max(((np.mean([np.clip(probe(r,dx,dz),0,6).mean() for r in H]),dx,dz) for dx in np.arange(-8,8.1,2) for dz in np.arange(-8,8.1,2))); print('Haus-Versatz OSM->DOM',best,len(H))
for dx in np.arange(best[1]-1.5,best[1]+1.6,.5):
    for dz in np.arange(best[2]-1.5,best[2]+1.6,.5): best=max(best,(np.mean([np.clip(probe(r,dx,dz),0,6).mean() for r in H]),dx,dz))
print('fein',best); V=np.array(best[1:]); D['haus']=[]
for r in H:
    p=probe(r,*V,10); hf=float(np.percentile(p,92)); ht=float(np.percentile(p,30))
    if np.median(p)<1.5: continue
    D['haus'].append([round(r[0]+V[0],1),round(r[1]+V[1],1),round(r[2],3),round(r[3],1),round(r[4],1),round(min(16,hf),1),round(max(2.2,ht),1)])
print('Häuser',len(D['haus']),D['haus'][:4])
# --- 4 Wege
D['weg']=[]
for e in E:
    k=e.get('tags',{}).get('highway')
    if k and 'geometry' in e:
        p=geo(e)+V; n=[q for q in p if -995<q[0]<-445 and 1385<q[1]<2195]
        if len(n)<2 or k in('steps','raceway','proposed') or e['tags'].get('service') or (k in('service','track') and -640<p[:,0].mean()<-430 and 1890<p[:,1].mean()<2130): continue
        L=[]; 
        for q in p:
            if -995<q[0]<-445 and 1385<q[1]<2195: L.append([round(float(q[0]),1),round(float(q[1]),1)])
            elif len(L)>1: break
        if len(L)>1 and not(k=='footway' and all(math.hypot(a+658,b-1655)<48 for a,b in L)): D['weg'].append([{'footway':1.8,'path':1.6,'track':2.8,'service':3.6,'secondary':7,'primary':7.5}.get(k,5.2),L])
print('Wege',len(D['weg']))
# --- 5 Bäume: Kronenspitzen aus DOM minus DGM
DOM=G  # nur Lesbarkeit
def baeume(X0,X1,Z0,Z1,ok,sp=1.0):
    x=np.arange(X0,X1,1.);z=np.arange(Z0,Z1,1.); X,Z=np.meshgrid(x,z); M=np.nan_to_num(chm(X,Z)); S=gaussian_filter(M,1.1); o=[]
    f=np.where(S>14,7,5); m=np.where(S>14,maximum_filter(S,7),maximum_filter(S,5)); I=np.argwhere((S>=m-1e-6)&(S>3.2))
    for a,b in I:
        if ok(x[b],z[a]): o.append([round(float(x[b]),1),round(float(z[a]),1),round(float(min(34,M[max(0,a-1):a+2,max(0,b-1):b+2].max())),1)])
    return o
hs=np.array([[h[0],h[1],math.hypot(h[3],h[4])/2] for h in D['haus']]); ring=np.array([[-699,1631],[-670,1628],[-651,1638],[-634,1647],[-618.8,1657],[-625,1666],[-629.4,1688.4],[-653,1677.5],[-678.6,1676],[-687,1662],[-703.5,1647],[-702,1641]])
def inP(R_,x,z):
    c=False
    for (a,b),(e,f_) in zip(R_,np.roll(R_,1,0)):
        if (b>z)!=(f_>z) and x<(e-a)*(z-b)/(f_-b)+a: c=not c
    return c
def okB(x,z):
    if T.query((x,z))[0]<70 or np.any(np.hypot(hs[:,0]-x,hs[:,1]-z)<hs[:,2]+1.5) or inP(ring,x,z): return False
    for q in((-699,1631,4.5),(-670,1628,5.5),(-651,1638,4.5),(-634.4,1647.2,4.5),(-618.8,1657,3.5),(-678.6,1676.2,5.5),(-629.4,1688.4,5)):
        if math.hypot(x-q[0],z-q[1])<q[2]: return False
    for a,b in zip(ring,np.roll(ring,-1,0)):
        v=b-a; s=np.clip(((x-a[0])*v[0]+(z-a[1])*v[1])/(v@v),0,1)
        if math.hypot(x-a[0]-v[0]*s,z-a[1]-v[1]*s)<2.4: return False
    return True
fr=[(-658,1660,430),(-660,1950,290)]; bb=baeume(-1090,-370,1230,2240,lambda x,z:any(math.hypot(x-a,z-b)<r for a,b,r in fr) and okB(x,z)); print('Bäume Burg',len(bb))
A0=(3566,-2608); ba=baeume(3300,3830,-2870,-2340,lambda x,z:4.6<math.hypot(x-A0[0],z-A0[1])<260); print('Bäume Acht',len(ba)); print('hoch',np.percentile([b[2] for b in bb],[10,50,90]),np.percentile([b[2] for b in ba],[10,50,90]))
def packB(L,x0,z0): return {'x':x0,'z':z0,'b':b64(np.array([[round((a-x0)*2),round((b-z0)*2),round(h*10)] for a,b,h in L]).ravel())}
D['baum']=[packB(bb,-1100,1220),packB(ba,3300,-2900)]; D['frei']=[list(q) for q in fr]+[[3566,-2608,262]]
# --- 5b Waldmaske (OSM landuse=forest/natural=wood) im 40-m-Raster
from PIL import Image,ImageDraw
I=Image.new('L',(w*4,h*4),0); dr=ImageDraw.Draw(I); px=lambda g:[tuple(((ll(p['lat'],p['lon'])-np.array([x0,z0]))/c*4).tolist()) for p in g]
def ringe(M):
    M=[list(m) for m in M if len(m)>1]; o=[]
    while M:
        r=M.pop()
        while r[0]!=r[-1]:
            for i,m in enumerate(M):
                if m[0]==r[-1]: r+=m[1:]; M.pop(i); break
                if m[-1]==r[-1]: r+=m[::-1][1:]; M.pop(i); break
            else: break
        o.append(r)
    return o
W=json.load(open(R.O+'wald.json'))['elements']; inn=[]
for e in W:
    if e['type']=='way' and e['tags'].get('natural')!='scrub' and len(e.get('geometry',[]))>3: dr.polygon(px(e['geometry']),fill=255)
for e in W:
    if e['type']=='relation':
        for rolle in('outer','inner'):
            M=[[(p['lat'],p['lon']) for p in m['geometry'] if p] for m in e.get('members',[]) if m['type']=='way' and (m.get('role') or 'outer')==rolle and m.get('geometry')]
            for g in ringe(M):
                if len(g)>3: (inn.append(g) if rolle=='inner' else dr.polygon(px([{'lat':a,'lon':b} for a,b in g]),fill=255))
for g in inn: dr.polygon(px([{'lat':a,'lon':b} for a,b in g]),fill=0)
I.save('wzD/waldmaske.png'); m=np.array(I).reshape(h,4,w,4).mean((1,3))>128; D['wald']=base64.b64encode(np.packbits(m.ravel()).tobytes()).decode(); print('Waldanteil',m.mean())
# --- 6 Fernrelief
na=128; r=[5300*1.115**i for i in range(14)]; aa=np.arange(na)/na*2*math.pi; XX=40+np.cos(aa)[None]*np.array(r)[:,None]; ZZ=277+np.sin(aa)[None]*np.array(r)[:,None]; la,lo=g2(XX,ZZ); Hf=K.hoehe(la,lo,11)-C0-el[0]; print('fern',Hf.min(),Hf.max(),round(r[-1])); D['fern']={'x':40,'z':277,'na':na,'r':[round(v) for v in r],'d':[int(round(v)) for v in Hf.ravel()],'dunst':.36}
D['mauer']=json.load(open('wzD_osm/mauer.json'))
json.dump(D,open('wzD_osm/daten.json','w'),separators=(',',':')); print({k:len(json.dumps(v)) for k,v in D.items()})
