# ahn_zan.py <Zwischenordner> : Zandvoort aus dem niederländischen Laserscan (AHN, Rijkswaterstaat über PDOK, CC0) und dem Luftbild (PDOK, CC BY 4.0).
# Schreibt: relief.json nah.zan (15-m-Raster, dm über Start/Ziel) und flaechen.zan.g (Gehölze [x, z, dm Höhe]), umfeld.json zan.c (Mobilheime westlich der Zielgeraden),
#           index.html TRACK_HD['nl-1948'].el (Fahrbahnhöhe in m über NAP). Danach python3 tools/dateiliste.py.
import json,math,os,re,sys,io,struct,urllib.request,numpy as np,tifffile,logging
from scipy import ndimage as nd
from PIL import Image,ImageDraw
from pyproj import Transformer
logging.disable(50); D=sys.argv[1].rstrip('/')+'/'; os.makedirs(D,exist_ok=True)
A,B_=Transformer.from_crs(4326,28992,always_xy=True),Transformer.from_crs(28992,4326,always_xy=True); mz=111194.93; mx=mz*math.cos(math.radians(52.3884))
rd=lambda x,z:A.transform(4.5405+np.asarray(x,float)/mx,52.3884-np.asarray(z,float)/mz)
X0,Z0,X1,Z1=-770,-1032,1570,1170
E0,E1,N0,N1=96554,98967,488067,490356   # RD-Rahmen um das Spielfeld
def hol(u,n):
    if not os.path.exists(D+n): open(D+n,'wb').write(urllib.request.urlopen(u,timeout=180).read())
    return D+n
def ahn(k):
    a=tifffile.imread(hol(f"https://service.pdok.nl/rws/ahn/wcs/v1_0?SERVICE=WCS&VERSION=2.0.1&REQUEST=GetCoverage&COVERAGEID={k}&FORMAT=image/tiff&SUBSET=x({E0},{E1})&SUBSET=y({N0},{N1})&SCALESIZE=x({(E1-E0)//2}),y({(N1-N0)//2})",k+'.tif')).astype(float); a[np.abs(a)>1000]=np.nan; return a
def fuell(a): i=nd.distance_transform_edt(np.isnan(a),return_distances=False,return_indices=True); return a[tuple(i)]
def an(a,x,z): e,n=rd(x,z); h,w=a.shape; return nd.map_coordinates(a,[(N1-n)/(N1-N0)*h-.5,(e-E0)/(E1-E0)*w-.5],order=1,mode='nearest')
roh=ahn('dtm_05m'); dtm=fuell(roh); dsm=ahn('dsm_05m'); dsm=np.where(np.isnan(dsm),dtm,dsm)
src=open('index.html',encoding='utf8').read(); i0=src.index('{"pts"',src.index("'nl-1948': {")); hd,ln=json.JSONDecoder().raw_decode(src[i0:]); P=np.array(hd['pts'],float); n=len(P); seg=np.hypot(*(np.roll(P,-1,0)-P).T).mean()
# --- Fahrbahnhöhe: Mittel über die Breite, 20 m geglättet
t=an(dtm,P[:,0],P[:,1]); t=nd.gaussian_filter1d(t,20/seg,mode='wrap'); H0=float(t[0])
print('Fahrbahn',t.min().round(2),t.max().round(2),'steilste Stelle %',(100*np.abs(np.diff(t)/seg).max()).round(1),'Start',H0)
hd['el']=[round(float(v),2) for v in t]; src=src[:i0]+json.dumps(hd,separators=(',',':'))+src[i0+ln:]; open('index.html','w',encoding='utf8').write(src)
# --- Gelände 15 m
c=15; w,h=(X1-X0)//c+1,(Z1-Z0)//c+1; f=nd.gaussian_filter(dtm,3); X,Z=np.meshgrid(X0+c*np.arange(w),Z0+c*np.arange(h)); g=an(f,X,Z)
r=json.load(open('relief.json')); r['nah']['zan']=dict(x0=X0,z0=Z0,c=c,w=w,h=h,d=[int(round((v-H0)*10)) for v in g.ravel()]); print('Raster',w,h,'über NAP',g.min().round(1),g.max().round(1))
# --- Bewuchs: Oberflächen- minus Geländemodell, ohne Bauten
gx,gz=np.arange(X0,X1,2.),np.arange(Z0,Z1,2.); XX,ZZ=np.meshgrid(gx,gz); V=an(dsm,XX,ZZ)-an(dtm,XX,ZZ)
R=lambda px,py:(px-470,py-552)
bau=[(-900,-440,-85,1200),(-37,-119,27,60),(30,-235,145,-45),(280,5,335,75),(-60,170,5,285),(-600,505,130,1200),(200,505,420,700),(805,395,890,475),(500,505,1100,1200),(-175,370,-135,410),(100,505,200,600)]   # Orte, Hallen, Tribüne, Boxen
frei=np.zeros(V.shape,bool)
for a,b,cc,d in bau: frei|=(XX>a)&(XX<cc)&(ZZ>b)&(ZZ<d)
M=Image.new('L',V.shape[::-1]); dr=ImageDraw.Draw(M)
for T in r['flaechen']['zan']['t']: dr.polygon([((x-X0)/2,(z-Z0)/2) for x,z in T],fill=1)
frei|=np.array(M)>0
from scipy.spatial import cKDTree
dist=cKDTree(P).query(np.c_[XX.ravel(),ZZ.ravel()])[0].reshape(V.shape); frei|=(dist<15)|((dist<34)&(V<1.8))   # Leitplanken, Banner, Zäune
Vf=np.where(frei,0,V); rng=np.random.default_rng(7); O=[]; bel=np.zeros(V.shape,bool)
idx=np.argwhere(Vf>.9); idx=idx[np.argsort(-Vf[idx[:,0],idx[:,1]]+rng.random(len(idx))*.6)]
for k,i in idx:
    if bel[k,i]: continue
    v=min(Vf[k,i],9); q=max(1,int(round(.42*v+.35))); 
    if dist[k,i]>420: q+=2
    bel[max(0,k-q):k+q+1,max(0,i-q):i+q+1]=1; O.append((XX[k,i]+rng.uniform(-.8,.8),ZZ[k,i]+rng.uniform(-.8,.8),v))
hoch=len(O); d=open('boden.bin','rb').read(); q=4
for _ in range(struct.unpack_from('<I',d,0)[0]):
    l=d[q]; k=d[q+1:q+1+l].decode(); bx,bz,bw,m=struct.unpack_from('<iiiI',d,q+1+l); b=d[q+17+l:q+17+l+m]; q+=17+l+m
    if k=='zan':
        o=[]; i=0
        while i<m:
            v=b[i]; e=v>>2; i+=1
            if not e: e,=struct.unpack_from('<H',b,i); i+=2
            o.append(np.full(e,v&3,'uint8'))
        K=np.concatenate(o).reshape(1024,1024); x0,z0,bb=bx,bz,bw
for _ in range(200000):   # niedriges Dünengestrüpp (unter 0,9 m, im Laserscan kaum sichtbar) auf den dunklen Flächen der Bodenkarte
    if len(O)-hoch>=6000: break
    j=rng.integers(n); a=rng.uniform(0,6.283); s=18+210*rng.random()**1.5; x,z=P[j,0]+s*math.cos(a),P[j,1]+s*math.sin(a); k,i=int((z-Z0)/2),int((x-X0)/2)
    if not(0<=k<V.shape[0] and 0<=i<V.shape[1]) or bel[k,i] or frei[k,i] or V[k,i]>.9 or dist[k,i]<17 or K[int((z-z0)/bb*1024),int((x-x0)/bb*1024)]!=2: continue
    bel[k,i]=1; O.append((x,z,.55+.45*rng.random()))
r['flaechen']['zan']['g']=[int(round(v)) for x,z,e in O for v in(x,z,e*10)]; print('Gehölze',hoch,'dazu Gestrüpp',len(O)-hoch,'Höhen',np.percentile([e for *_,e in O[:hoch]],[10,50,90]).round(1))
json.dump(r,open('relief.json','w'),separators=(',',':'),ensure_ascii=False)
# --- Mobilheime (Umrisse und Höhe aus dem Laserscan), Dachton aus dem Luftbild
def rect(P):
    best=None
    for a in np.arange(0,math.pi/2,.03):
        c_,s_=math.cos(a),math.sin(a); Q=P@np.array([[c_,-s_],[s_,c_]]); lo,hi=Q.min(0),Q.max(0); f=np.prod(hi-lo)
        if best is None or f<best[0]: best=(f,a,(lo+hi)/2,hi-lo)
    _,a,m,sz=best; c_,s_=math.cos(a),math.sin(a); m=np.array([[c_,-s_],[s_,c_]])@m
    if sz[0]<sz[1]: a+=math.pi/2; sz=sz[::-1]
    return m,a,sz
cam=[(-215,-245),(-80,-215),(-75,-120),(-110,-60),(-95,20),(-240,175),(-330,110),(-230,-120)]
ec=np.array([rd(*q) for q in cam]); (e0,n0),(e1,n1)=np.floor(ec.min(0)).astype(int)-5,np.ceil(ec.max(0)).astype(int)+5; C=[]   # Ausschnitt in voller Auflösung (0,5 m); die BAG kennt hier nur die Schuppen, nicht die Mobilheime
def fein(k):
    a=tifffile.imread(hol(f"https://service.pdok.nl/rws/ahn/wcs/v1_0?SERVICE=WCS&VERSION=2.0.1&REQUEST=GetCoverage&COVERAGEID={k}&FORMAT=image/tiff&SUBSET=x({e0},{e1})&SUBSET=y({n0},{n1})&SCALESIZE=x({(e1-e0)*2}),y({(n1-n0)*2})",k+'_camp.tif')).astype(float); a[np.abs(a)>1000]=np.nan; return a
a,b=fein('dtm_05m'),fein('dsm_05m'); vf=np.nan_to_num(b-fuell(a)); M=Image.new('L',vf.shape[::-1]); ImageDraw.Draw(M).polygon([(float((e-e0)*2),float((n1-q)*2)) for e,q in (rd(x,z) for x,z in cam)],fill=1); M=np.array(M)>0
kern=nd.binary_opening((vf>1.9)&(vf<4.6)&M,np.ones((4,4))); lab,nn=nd.label(kern)
for j,sl in enumerate(nd.find_objects(lab),1):
    k,i=np.nonzero(lab[sl]==j); fl=len(k)/4
    if fl<13 or fl>110: continue
    lo,la=B_.transform(e0+(i+sl[1].start+.5)/2,n1-(k+sl[0].start+.5)/2); m,a,sz=rect(np.c_[(lo-4.5405)*mx,-(la-52.3884)*mz]); 
    if fl/np.prod(sz+.5)<.55: continue
    C.append([m,a,sz+.4])
L=None
if os.path.exists(D+'luft1.npy'): L=np.load(D+'luft1.npy')
U=json.load(open('umfeld.json')); out=[]
for m,a,sz in C:
    k,i=int((m[1]-Z0)/2),int((m[0]-X0)/2); hh=float(np.clip(np.percentile(V[k-1:k+2,i-1:i+2],80),2.3,3.6)); ton=int(L[int(m[1]-Z0)-1:int(m[1]-Z0)+2,int(m[0]-X0)-1:int(m[0]-X0)+2].mean()) if L is not None else 150
    out.append([round(float(m[0]),1),round(float(m[1]),1),round(float(a),2),round(float(sz[0]),1),round(float(sz[1]),1),round(hh,1),ton])
U['zan']['c']=out; json.dump(U,open('umfeld.json','w'),separators=(',',':'),ensure_ascii=False); print('Mobilheime',len(out),'Maße',np.percentile([o[3] for o in out],[10,50,90]),np.percentile([o[4] for o in out],[10,50,90]),'Dachton',np.percentile([o[6] for o in out],[10,50,90]))
