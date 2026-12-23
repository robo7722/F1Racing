# boden_wueste.py strecke : Bodenkarte der Golfstrecken (yas, bhr, jed, qat). Grundboden Sand, grün = Rasen/Bepflanzung, blau = Asphalt und Pflaster.
# Nutzt Ausrichtung, Luftbild und OSM-Ausschnitt, die boden.py angelegt hat (boden.py zuerst laufen lassen), und überschreibt Scratchpad/osm/boden_<k>.png; danach boden_packen.py
import os,sys,math,json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
BP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'boden.py'); BZ=open(BP,encoding='utf8').read().split('\n'); zeile=lambda a: next(i for i,z in enumerate(BZ) if z.startswith(a)); TEIL1='\n'.join(BZ[:zeile('a,b=gp(x0,z0)')]); TEIL2='\n'.join(BZ[zeile('import xml'):zeile('def art')])
exec(TEIL1); I=np.asarray(Image.open(S+f'../boden_{k}.jpg').convert('RGB').crop((0,0,1024,1024)),float); exec(TEIL2)
mm=B/1024; px=lambda x,z:((x-x0)/B*1024,(z-z0)/B*1024); f=[nd.gaussian_filter(I[...,q],1.0) for q in range(3)]; r,g,b=f; l=(r+g+b)/3; o=dict.fromkeys(('gras','sand','fest','wasser','geb')); 
for c in o: o[c]=Image.new('L',(1024,1024))
D_={c:ImageDraw.Draw(v) for c,v in o.items()}
for w in X.iter('way'):
    t={q.get('k'):q.get('v') for q in w.iter('tag')}; P=wp[w.get('id')]; zu=len(P)>3 and P[0]==P[-1]; hw=t.get('highway')
    if zu:
        c='geb' if 'building' in t else 'wasser' if t.get('natural')=='water' else 'gras' if t.get('landuse') in ('grass','meadow','greenery','recreation_ground') or t.get('leisure') in ('garden','pitch') else 'sand' if t.get('natural') in ('sand','shingle') else 'fest' if t.get('amenity')=='parking' or t.get('area')=='yes' or hw=='pedestrian' or t.get('man_made') in ('pier','bridge') else None
        if c=='fest' and abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2*mm*mm>260000: c=None   # Umring der ganzen Anlage, keine Fläche
        if c: D_[c].polygon(P,fill=255); continue
    if hw and hw not in ('path','track','construction','steps') and len(P)>1: D_['fest'].line(P,fill=255,width=max(1,round({'raceway':13,'secondary':11,'motorway':12,'tertiary':9,'footway':3,'cycleway':3}.get(hw,7)/mm)))
o={c:np.asarray(v)>0 for c,v in o.items()}
gs=4.5 if k=='yas' else 7.5; gruen=(g-(r+b)/2>gs)&(l<120)&(g>b+4)&((k=='yas')|((g-(r+b)/2)/(l+1)>.11)); grau=(r-b<np.where(l>150,20,16))&~gruen&(l>34); wasser=o['wasser']|((l<52)&(b>r+4)&~gruen)|((b>r+22)&(l<95)&(g>r+18))
if k=='yas': wasser|=(l<34)&(r<16)
gross=lambda M,m2:(lambda L_,n:np.isin(L_,1+np.where(nd.sum(M,L_,range(1,n+1))*mm*mm>m2)[0]))(*nd.label(M))
wasser=gross(nd.binary_opening(wasser,iterations=2),30000)
gras=(gruen|o['gras'])&~o['fest']&~wasser; fest=(grau|o['fest']|o['geb'])&~wasser&~(o['gras']&~o['fest'])&~(o['sand']&~grau); gras&=~(grau&~o['gras'])
Gp=np.array([px(*p) for p in m.dicht(np.r_[G,G[:1]])]); bahn=np.ones((1024,1024),bool); bahn[Gp[:,1].astype(int).clip(0,1023),Gp[:,0].astype(int).clip(0,1023)]=False; ab=nd.distance_transform_edt(bahn)*mm
if k=='yas':   # im Luftbild ist innerhalb der Anlage alles, was kein Rasen ist, Asphalt oder Pflaster; Sand liegt nur östlich des Kanals und auf Baufeldern weit draußen
    zz,xx=np.mgrid[0:1024,0:1024]; hx,hz=x0+xx*mm,z0+zz*mm; hafen=(hx>-90)&(hx<455)&(hz>-20)&(hz<500); gras&=~hafen|o['gras']; wasser&=~hafen   # Hafen: Stege und Boote sind kein Rasen; das Becken selbst zeichnet das Spiel
    fest|=(ab<230)&~gras&~wasser&~(r-b>52); fest|=hafen&~gras
if k=='jed': fest|=(ab<70)&~gras&~wasser
fest=nd.binary_closing(fest,iterations=2)&~wasser&~gras
gl=lambda M,m2:gross(nd.gaussian_filter(M.astype(float),1.0)>.5,m2)
gras=gl(gras,250); fest=gl(fest|o['fest'],500)&~gras; leer=~gras&~fest&~wasser; fest|=leer&~gross(leer,1500)
if k=='yas':   # am Luftbild (Esri, Raster 20 m) von Hand abgegriffen: große geschlossene Rasenflächen, gerade Wege, Parkplätze, Sandstreifen hinter der Haupttribüne
    from shapely.geometry import Polygon,box
    from shapely.ops import unary_union
    def glatt(M,mi,t):   # Flächen aus dem Luftbild zu Vielecken mit geraden Kanten begradigen
        M=nd.binary_opening(nd.binary_closing(M,iterations=2),iterations=2); R=[]
        for y in range(1024):
            z=np.flatnonzero(np.diff(np.r_[0,M[y].astype(int),0])); R+=[box(u,y,v,y+1) for u,v in zip(z[::2],z[1::2])]
        P=unary_union(R).buffer(t*.5,join_style=2).buffer(-t,join_style=2).buffer(t*.5,join_style=2).simplify(t); im_=Image.new('L',(1024,1024)); d_=ImageDraw.Draw(im_)
        for g_ in getattr(P,'geoms',[P]):
            if g_.geom_type!='Polygon' or g_.area*mm*mm<mi: continue
            d_.polygon(list(g_.exterior.coords),fill=1)
            for h_ in g_.interiors:
                if Polygon(h_).area*mm*mm>mi: d_.polygon(list(h_.coords),fill=0)
        return np.asarray(im_)>0
    gras=glatt(gras&~o['fest'],1800,2.2)&~wasser; sand_=glatt(~gras&~fest&~wasser,4000,2.2); fest=~gras&~sand_&~wasser
    LA=Image.fromarray(np.where(gras,2,np.where(fest,3,0)).astype('uint8')); dr=ImageDraw.Draw(LA); q_=lambda L:[px((u-828)/2.12,(v-530)/2.12-500) for u,v in L]
    fl=lambda c,L:dr.polygon(q_(L),fill=c); weg=lambda L,b,c=3:(dr.line(q_(L),fill=c,width=max(1,round(b/mm)),joint='curve'))
    fl(2,[(270,985),(420,420),(560,20),(900,20),(900,600),(860,480),(880,640),(1040,780),(1180,840),(1100,850),(1080,945),(750,960),(640,955),(560,945),(300,970)])
    fl(2,[(980,40),(1130,140),(1150,310),(1145,470),(1090,560),(1000,600),(930,540),(915,320),(955,200)]); fl(0,[(960,530),(1055,585),(1085,650),(1000,650),(945,590)]); fl(2,[(1160,580),(1140,525),(1400,560),(1400,900),(1310,890),(1295,745),(1130,700)]); fl(3,[(1140,630),(1300,650),(1300,735),(1130,700)])
    weg([(620,410),(735,378),(785,450),(792,560),(830,655),(880,725),(980,795),(1095,845)],9); weg([(735,378),(540,425),(472,460),(462,560),(470,650),(500,690)],8); weg([(500,690),(610,770),(700,850)],9)
    fl(3,[(500,680),(580,745),(555,790),(400,905),(340,870),(470,740)]); fl(3,[(700,850),(830,890),(830,950),(740,945)]); weg([(270,970),(330,968),(420,935),(520,890),(590,890),(650,925)],12); dr.ellipse([*q_([(657,895)])[0],*q_([(747,985)])[0]],fill=3); dr.ellipse([*q_([(684,922)])[0],*q_([(720,958)])[0]],fill=2)
    weg([(740,960),(860,970),(1060,945),(1085,860)],9); weg([(650,965),(480,1015),(340,1030),(255,1080),(245,1390)],9); fl(0,[(950,872),(1060,838),(1062,900),(952,925)])
    fl(3,[(392,1055),(1140,972),(1185,1240),(420,1300)]); fl(2,[(270,1060),(385,1030),(390,1110),(270,1120)]); fl(3,[(265,1125),(400,1115),(415,1390),(265,1390)]); fl(0,[(425,1302),(1160,1215),(1195,1270),(480,1392),(375,1392)])
    A_=np.asarray(LA); land=~wasser; gras=(A_==2)&land; fest=(A_==3)&land
aus=np.stack([np.zeros_like(gras),gras,fest],-1).astype('uint8')*255; im=Image.fromarray(aus); im.save(S+f'boden_{k}.png'); json.dump([round(float(x0)),round(float(z0)),round(B)],open(S+f'boden_{k}.json','w'))
V=Image.new('RGB',(2048,1024)); V.paste(Image.fromarray(I.astype('uint8')),(0,0)); W_=np.where(gras[...,None],[70,120,50],np.where(fest[...,None],[120,120,122],np.where(wasser[...,None],[20,50,90],[205,180,135]))).astype('uint8'); V.paste(Image.fromarray(W_),(1024,0)); d=ImageDraw.Draw(V); d.line([(a+1024,c) for a,c in Gp],fill=(220,30,30),width=1); V.save(S+f'../bodenw_{k}.jpg',quality=88)
print(k,'m je Punkt %.2f'%mm,'Rasen %.2f befestigt %.2f Sand %.2f Wasser %.2f'%tuple(float(v.mean()) for v in (gras,fest,~gras&~fest&~wasser,wasser)))
