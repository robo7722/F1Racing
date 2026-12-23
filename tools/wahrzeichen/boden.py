# Bodenkarte Baku aus OSM-Grünflächen (Stadt = befestigt) -> osm/boden_baku.png/.json und Anhang an boden.bin; Grünflächen Singapur -> WZA_SGP.G
import json,math,struct,sys,re,numpy as np
from PIL import Image,ImageDraw
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from wzA_ex import V,korridor; from wzA_geo import K,D; from wzA_map import px
def f(k,g): _,lo,la,_s=K[k]; v=V[k]; x=(g['lon']-lo)*D*math.cos(math.radians(la)); z=-(g['lat']-la)*D; return (x*v[2]-z*v[3]+v[0],x*v[3]+z*v[2]+v[1])
def polys(k):
    for e in json.load(open(f'osm/wzA_gr_{k}.json')):
        t=e.get('tags',{}); L=[e['geometry']] if 'geometry' in e else [m['geometry'] for m in e.get('members',[]) if m.get('role')=='outer' and 'geometry' in m]
        for g in L:
            P=[f(k,q) for q in g]
            if len(P)>3:
                p=Polygon(P).buffer(0)
                if not p.is_empty: yield t,p
R=r'C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/wzA'
def baku():
    T=np.array([q[:2] for q in px('baku')['p']]); lo,hi=T.min(0)-700,T.max(0)+700; B=float(max(hi-lo)); c=(lo+hi)/2; x0,z0=c-B/2; n=1024; s=n/B; W=Image.new('L',(n,n),3); d=ImageDraw.Draw(W); rs=np.random.RandomState(4)
    for t,p in polys('baku'):
        if t.get('amenity')=='parking' or t.get('leisure') in('pitch','playground'): continue
        w=t.get('natural')=='wood' or t.get('landuse')=='forest'
        for g in getattr(p,'geoms',[p]):
            if g.area>140: d.polygon([((x-x0)*s,(z-z0)*s) for x,z in g.exterior.coords],fill=2 if w or t.get('leisure') in('park','garden') and g.area>4000 else 0)
    a=np.asarray(W).copy(); yy,xx=np.mgrid[0:n,0:n]; from scipy import ndimage as nd; r=nd.gaussian_filter(rs.rand(n,n),3); a[(a==2)&(r<np.median(r))]=0   # Parks: Bäume in Gruppen, dazwischen Rasen
    out=np.stack([a==1,a==2,a==3],-1).astype('uint8')*255; Image.fromarray(out).save('osm/boden_baku.png'); json.dump([round(float(x0)),round(float(z0)),round(B)],open('osm/boden_baku.json','w')); print('baku',[round(float((a==i).mean()),3) for i in range(4)],x0,z0,B)
    q=a.ravel(); e=np.flatnonzero(np.diff(q))+1; st=np.r_[0,e]; ln=np.diff(np.r_[st,len(q)]); b=bytearray()
    for v,m0 in zip(q[st],ln):
        m0=int(m0)
        while m0>0:
            m=min(m0,65535); b+=bytes([int(v)|m<<2]) if m<64 else bytes([int(v)])+struct.pack('<H',m); m0-=m
    d=open(R+'/boden.bin','rb').read(); o=4; E={}
    for _ in range(struct.unpack_from('<I',d,0)[0]):
        l=d[o]; k=d[o+1:o+1+l].decode(); m=struct.unpack_from('<I',d,o+1+l+12)[0]; E[k]=d[o:o+1+l+16+m]; o+=1+l+16+m
    E['baku']=b'\x04baku'+struct.pack('<iiiI',round(float(x0)),round(float(z0)),round(B),len(b))+bytes(b); open(R+'/boden.bin','wb').write(struct.pack('<I',len(E))+b''.join(E[k] for k in sorted(E))); print('boden.bin',sorted(E),len(b))
def sgp():
    KO,LI=korridor('sgp',1.0); ST=[]
    for l,dd,x,z,r,o in px('sgp')['stands']: c,s=math.cos(r),math.sin(r); ST.append(Polygon([(x+a*c+b*s,z-a*s+b*c) for a,b in((-1,-l/2-2),(dd+2,-l/2-2),(dd+2,l/2+2),(-1,l/2+2))]))
    s=open('wzA_src/data_sgp.js',encoding='utf8').read(); i=s.index('= {')+2; j=s.rindex('}')+1; Q=json.loads(s[i:j]); g_=lambda r:Polygon([(r[i]/10,r[i+1]/10) for i in range(0,len(r),2)]).buffer(0)
    geb=unary_union([g_(t[-1]) for t in Q['T']]+[g_(r) for a in Q['N'].values() if a for r in (a if isinstance(a[0],list) else [a]) if len(r)>5]).buffer(.6); weg=unary_union([KO.buffer(9),*ST,geb]); bay=Polygon(json.load(open('wzA_bay.json'))).buffer(2.5); G=[]; da=None
    for t,p in sorted(polys('sgp'),key=lambda q:-q[1].area):
        art=1 if t.get('amenity')=='parking' else 2 if t.get('leisure') in('pitch','playground') else 0; p=p.difference(weg).difference(bay)
        if da is not None: p=p.difference(da)
        for g in getattr(p,'geoms',[p]):
            if g.geom_type!='Polygon' or g.area<160 or LI.distance(g)>520: continue
            g=Polygon(g.exterior,[h for h in g.interiors if Polygon(h).area>60]); H=[g]
            while any(h.interiors for h in H):   # Löcher aufschneiden
                H2=[]
                for h in H:
                    if not h.interiors: H2.append(h); continue
                    c=Polygon(h.interiors[0]).centroid; H2+=[u for u in getattr(h.difference(LineString([(c.x,-3000),(c.x,3000)]).buffer(.03)),'geoms',[h]) if u.geom_type=='Polygon' and u.area>40]
                H=H2
            for h in H:
                r=[round(v*10) for q in list(h.simplify(.8).exterior.coords)[:-1] for v in q]
                if len(r)>5: G.append([art,r])
            da=g.buffer(.05) if da is None else da.union(g.buffer(.05))
    Q['G']=G; s=s[:i]+json.dumps(Q,separators=(',',':'))+s[j:]; open('wzA_src/data_sgp.js','w').write(s); print('sgp Grün',len(G),sum(len(g[1])//2 for g in G),[sum(g[0]==i for g in G) for i in range(3)])
baku(); sgp()
