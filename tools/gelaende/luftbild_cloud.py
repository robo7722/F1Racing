"""Esri-Luftbild in Spielkoordinaten (nur zum Vermessen, nicht fürs Spiel), ohne Kartendateien des Surface.
   python3 tools/gelaende/luftbild_cloud.py <lat0> <lon0> <x> <z> <halbe_breite> <zoom> <ziel.jpg> [linie.json]
lat0/lon0 = Koordinaten des Ursprungs (steht im Kopf der Streckendaten in index.html), x = Osten, z = Süden in Metern.
KARTE=gsi (Umgebungsvariable) nimmt das amtliche Luftbild Japans (bis Zoom 18).
linie.json = [[x,z],…] wird gelb eingezeichnet (Streckenlinie: zur Kontrolle der Ausrichtung). Gitter 20 m bzw. 100 m."""
import os,sys,io,json,math,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
# WAYBACK=<Nummer> nimmt eine andere Aufnahme, wenn die aktuelle Wolken zeigt. Achtung: das Datum der Veröffentlichung ist nicht das der Aufnahme! 27982 zeigt Silverstone vom 29.06.2018 (0,5 m), 32246 vom 18.06.2025 (0,34 m); Aufnahmedatum immer über metadataLayerUrl/4 (SRC_DATE2) abfragen
BASIS='https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/'+os.environ['WAYBACK'] if os.environ.get('WAYBACK') else 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile'
la,lo,X,Z,R=map(float,sys.argv[1:6]); z=int(sys.argv[6]); n=2**z*256; mx,my=111320*math.cos(math.radians(la)),110574
def px(x,y): a=la-y/my; return (lo+x/mx+180)/360*n,(1-math.asinh(math.tan(math.radians(a)))/math.pi)/2*n
a,b=px(X-R,Z-R),px(X+R,Z+R); T=[(i,j) for i in range(int(a[0]//256),int(b[0]//256)+1) for j in range(int(a[1]//256),int(b[1]//256)+1)]
def h(t):
    for _ in range(3):
        try: return t,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request((f'https://cyberjapandata.gsi.go.jp/xyz/seamlessphoto/{z}/{t[0]}/{t[1]}.jpg' if os.environ.get('KARTE')=='gsi' else BASIS+f'/{z}/{t[1]}/{t[0]}'),headers={'User-Agent':'map-lookup/1.0'}),timeout=20).read())).convert('RGB')
        except Exception: pass
    return t,None
W=Image.new('RGB',(int(b[0]-a[0]),int(b[1]-a[1])))
with ThreadPoolExecutor(8) as ex:
    for t,i in ex.map(h,T):
        if i: W.paste(i,(int(t[0]*256-a[0]),int(t[1]*256-a[1])))
k=1200/W.size[0]; W=W.resize((1200,int(W.size[1]*k))); D=ImageDraw.Draw(W); P=lambda x,y:tuple((p-q)*k for p,q in zip(px(x,y),a))
s=20 if R<=160 else 100
for i in range(int((X-R)//s)+1,int((X+R)//s)+1): D.line([P(i*s,Z-R),P(i*s,Z+R)],fill=(255,255,255) if i%5==0 else (150,150,150)); D.text(P(i*s,Z-R),str(i*s),fill='yellow')
for i in range(int((Z-R)//s)+1,int((Z+R)//s)+1): D.line([P(X-R,i*s),P(X+R,i*s)],fill=(255,255,255) if i%5==0 else (150,150,150)); D.text(P(X-R,i*s),str(i*s),fill='yellow')
if len(sys.argv)>8: L=json.load(open(sys.argv[8])); D.line([P(*q) for q in L],fill='yellow',width=1)
W.save(sys.argv[7],quality=88)
