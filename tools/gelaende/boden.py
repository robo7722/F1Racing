# boden.py strecke : Bodenbedeckung (rot = Schotter/Sand, grün = Wald, blau = Asphalt/Beton) aus der Farbe des Esri-Luftbilds, in Spielkoordinaten, 1024 x 1024 -> Scratchpad/osm/boden_<k>.png; danach boden_packen.py -> boden.bin fürs Spiel
# Es wird nur die Klasse je Fläche abgeleitet, kein Bildinhalt übernommen
import sys,os,math,json,io,urllib.request,urllib.error,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
P=os.getcwd(); S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); k=sys.argv[1]; sys.argv=['x','mapzen','0']
import reg as m
D,G,St,q=m.reg(k); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
for Q,t in St:
    for x in e:
        if len(x['geometry'])==len(Q) and x['tags']==t: C.append((np.array(Q)-np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0).mean(0))
T0=np.array(C); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0); G=np.array(G,float)
RW=[m.dicht(np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0) for x in e if x['tags'].get('highway')=='raceway' and len(x['geometry'])>1]
if RW:
    tr=cKDTree(np.concatenate(RW)); Gd=m.dicht(np.r_[G,G[:1]]); gut=lambda t:(lambda d:np.median(d)+np.quantile(d,.85))(tr.query(Gd[::2]-t)[0]); b=min((gut(t0+[a,c]),a,c) for a in range(-48,49,8) for c in range(-48,49,8)); t=t0+[b[1],b[2]]
    for st in (4,2,1,.5):
        for _ in range(6): t=min((t+[a*st,c*st] for a in (-1,0,1) for c in (-1,0,1)),key=gut)
    if gut(t)<gut(t0)-.5: print(k,'Verschiebung',t-t0); t0=t
lo,hi=G.min(0)-700,G.max(0)+700; B=float(max(hi-lo)); c=(lo+hi)/2; x0,z0=c-B/2; z=17; n=2**z; gp=lambda x,y:((((x-t0[0])/M0[0,0]+lo0)+180)/360*n*256,(1-math.asinh(math.tan(math.radians((y-t0[1])/M0[1,1]+la0)))/math.pi)/2*n*256)
a,b=gp(x0,z0),gp(x0+B,z0+B); i0,j0=int(a[0]//256),int(a[1]//256); nx,ny=int(b[0]//256)-i0+1,int(b[1]//256)-j0+1; W=Image.new('RGB',(nx*256,ny*256))
def h(t):
    for _ in range(3):
        try: return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{j0+t[1]}/{i0+t[0]}',headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read())).convert('RGB')
        except Exception: pass
    return t,None
fehlt=0
with ThreadPoolExecutor(8) as ex:
    for t,i in ex.map(h,[(i,j) for i in range(nx) for j in range(ny)]):
        if i: W.paste(i,(t[0]*256,t[1]*256))
        else: fehlt+=1
W=W.crop((int(a[0]-i0*256),int(a[1]-j0*256),int(b[0]-i0*256),int(b[1]-j0*256))).resize((1024,1024),Image.BOX); I=np.asarray(W,float); r,g,bl=I[...,0],I[...,1],I[...,2]
# Sichere Beispielflächen aus OpenStreetMap: Wald, befestigt, Wiese/Feld – daran lernt der Klassifikator die Farben genau dieses Luftbilds
import xml.etree.ElementTree as ET
from PIL import ImageDraw
g0,g1=G.min(0)-420,G.max(0)+420; geo=lambda x,y:((x-t0[0])/M0[0,0]+lo0,(y-t0[1])/M0[1,1]+la0); a,b=geo(g0[0],g1[1]),geo(g1[0],g0[1]); of=f'osmmap_{k}.xml'
def karte(w_,s_,o_,n_,t=0):   # dichte Städte: Abfrage vierteln, bis der Server sie annimmt
    try: return [ET.fromstring(urllib.request.urlopen(urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox=%.5f,%.5f,%.5f,%.5f'%(w_,s_,o_,n_),headers={'User-Agent':'map-lookup/1.0'}),timeout=70).read())]
    except urllib.error.HTTPError as x:
        if x.code!=400 or t>2: raise
        u,v=(w_+o_)/2,(s_+n_)/2; return karte(w_,s_,u,v,t+1)+karte(u,s_,o_,v,t+1)+karte(w_,v,u,n_,t+1)+karte(u,v,o_,n_,t+1)
if not os.path.exists(of):
    W_=karte(a[0],a[1],b[0],b[1]); da=set(); X=ET.Element('osm')
    for w_ in W_:
        for q in w_:
            if (q.tag,q.get('id')) not in da: da.add((q.tag,q.get('id'))); X.append(q)
    ET.ElementTree(X).write(of)
X=ET.parse(of).getroot(); nd_={q.get('id'):((float(q.get('lon'))-lo0)*M0[0,0]+t0[0],(float(q.get('lat'))-la0)*M0[1,1]+t0[1]) for q in X.iter('node')}; pix=lambda p:((p[0]-x0)/B*1024,(p[1]-z0)/B*1024); L={c:Image.new('L',(1024,1024)) for c in ('wald','fest','wiese','geb','wasser')}; Dr={c:ImageDraw.Draw(v) for c,v in L.items()}
wp={w.get('id'):[pix(nd_[q.get('ref')]) for q in w.iter('nd') if q.get('ref') in nd_] for w in X.iter('way')}
def art(t):
    if 'building' in t: return 'geb'
    if t.get('natural')=='water' or t.get('waterway')=='riverbank': return 'wasser'
    if t.get('landuse')=='forest' or t.get('natural')=='wood': return 'wald'
    if t.get('amenity')=='parking' or t.get('landuse')=='garages' or (t.get('highway') and t.get('area')=='yes') or t.get('aeroway')=='apron': return 'fest'
    if t.get('landuse') in ('meadow','grass','farmland','village_green','recreation_ground','orchard','vineyard') or t.get('natural') in ('grassland','heath') or t.get('leisure') in ('golf_course','park'): return 'wiese'
for o in list(X.iter('way'))+list(X.iter('relation')):
    t={q.get('k'):q.get('v') for q in o.iter('tag')}; c=art(t); R=[wp[o.get('id')]] if o.tag=='way' else [wp[q.get('ref')] for q in o.iter('member') if q.get('role')=='outer' and q.get('ref') in wp]
    if o.tag=='relation' and c:   # offene Teilstücke zu Ringen zusammensetzen, Unvollständiges weglassen
        R=[list(r) for r in R if len(r)>1]; Z_=[]
        while R:
            r=R.pop(); weiter=True
            while r[0]!=r[-1] and weiter:
                weiter=False
                for u,v in enumerate(R):
                    if v[0]==r[-1]: r+=v[1:]
                    elif v[-1]==r[-1]: r+=v[::-1][1:]
                    else: continue
                    R.pop(u); weiter=True; break
            if r[0]==r[-1]: Z_.append(r)
        R=Z_
    for r in R:
        if c and len(r)>2 and (o.tag=='relation' or r[0]==r[-1]): Dr[c].polygon(r,fill=255)
        elif o.tag=='way' and t.get('highway') in ('raceway','service','residential','unclassified','tertiary','secondary','primary','motorway','trunk') and t.get('surface','asphalt') in ('asphalt','paved','concrete') and len(r)>1: Dr['fest'].line(r,fill=255,width=max(1,round((9 if t['highway'] in ('raceway','motorway','trunk','primary') else 5)/B*1024)))
L={c:np.asarray(v)>0 for c,v in L.items()}; l=I.mean(-1); f1=[nd.gaussian_filter(I[...,q],.8) for q in range(3)]; f2=[nd.gaussian_filter(I[...,q],3) for q in range(3)]; rau=np.sqrt(nd.gaussian_filter((l-nd.gaussian_filter(l,2))**2,2.2)); s1=sum(f1)+1; F_=np.stack([np.log(s1),f1[0]/s1*9,f1[1]/s1*9,np.log(sum(f2)+1),f2[0]/(sum(f2)+1)*9,f2[1]/(sum(f2)+1)*9,np.log(rau+1)],-1).reshape(-1,7)
rng=np.random.default_rng(1); kern=lambda M,q:nd.binary_erosion(M,iterations=q); pr={'wald':kern(L['wald'],2),'fest':L['fest']&~L['geb'],'wiese':kern(L['wiese'],2)&~L['wald']&~L['fest']&~L['geb']&~L['wasser']}; print({c:int(v.sum()) for c,v in pr.items()})
Kl=[]; 
for c,v in pr.items():   # je Klasse drei Gauß-Glocken (k-Mittelwerte), damit z. B. helle und dunkle Wiesen Platz haben
    q=np.flatnonzero(v.ravel()); 
    if len(q)<300: continue
    D_=F_[rng.choice(q,min(len(q),14000),replace=False)]; Z=D_[rng.choice(len(D_),3,replace=False)]; sg=D_.std(0)+1e-6
    for _ in range(12): n_=np.argmin((((D_[:,None]-Z[None])/sg)**2).sum(-1),1); Z=np.stack([D_[n_==u].mean(0) if (n_==u).sum()>30 else Z[u] for u in range(3)])
    for u in range(3):
        E=D_[n_==u]
        if len(E)>60: V_=np.cov(E.T)+np.eye(7)*2e-3; Kl.append((c,E.mean(0),np.linalg.inv(V_),np.linalg.slogdet(V_)[1],len(E)/len(D_)))
sc={}
for c,mu,iv,ld,ga in Kl: d_=F_-mu; v=math.log(ga)-.5*(ld+np.einsum('ij,jk,ik->i',d_,iv,d_)); sc[c]=np.logaddexp(sc[c],v) if c in sc else v
N_=list(sc); W_=np.stack([nd.gaussian_filter(np.clip(sc[c],-60,20).reshape(1024,1024),1.2) for c in N_]); kls=np.array(N_)[W_.argmax(0)]
jr,jg,jb=f1; jl=s1/3; satt=(np.maximum(np.maximum(jr,jg),jb)-np.minimum(np.minimum(jr,jg),jb))/np.maximum(np.maximum(np.maximum(jr,jg),jb),1)
hell=(jr>=jb+12)&(jl>128)&(jg-(jr+jb)/2<6)&(satt>.10)
wald=(kls=='wald')&~L['fest']&~L['geb']; gru=nd.gaussian_filter(jg-(jr+jb)/2,1.0); A=(kls=='fest')&~hell&(gru<max(3.5,.45*float(np.median(gru[pr['wiese']])) if pr['wiese'].any() else 3.5))|L['fest'];   # Randstreifen aus Gras zählen nicht als befestigt
sand=hell&(kls!='wald')&~L['fest']&~L['geb']; wald&=~L['wasser']; A&=~L['wasser']; sand&=~L['wasser']
gross=lambda M,mi:(lambda L_,n:np.isin(L_,1+np.where(nd.sum(M,L_,range(1,n+1))>mi)[0]))(*nd.label(M)); gl=lambda M:nd.gaussian_filter(M.astype(float),1.1)>.5
wald=gross(gl(wald),30); A=gross(gl(A)|L['fest']&(nd.uniform_filter(L['fest'].astype(float),3)>.3),12)&~wald; sand=gross(gl(sand),14)&~wald&~A
out=np.stack([sand,wald,A],-1).astype('uint8')*255; im=Image.fromarray(out); im.save(S+f'boden_{k}.png'); json.dump([round(float(x0)),round(float(z0)),round(B)],open(S+f'boden_{k}.json','w')); V=Image.new('RGB',(2048,1024)); V.paste(W,(0,0)); V.paste(im,(1024,0)); V.save(S+f'../boden_{k}.jpg'); print(k,'fehlende Kacheln',fehlt,'Anteile Sand/Wald/befestigt',[round(float(v.mean()),2) for v in (sand,wald,A)],'')
