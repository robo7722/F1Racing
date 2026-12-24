"""Luftbild entlang der Strecke abgerollt (nur zum Vermessen, nicht fürs Spiel): je Zeile 500 m, oben links der Fahrbahn, unten rechts.
   python3 tools/gelaende/abrollen.py <ausgabe von abroll.js> <lat0> <lon0> <ziel ohne .jpg> [versatz.json]
versatz.json = [[s, quer], …]: um wie viele Meter die Fahrbahn im Luftbild nach rechts versetzt liegt (dazwischen linear).
GRAD=111194.93 (Umgebungsvariable) für Zandvoort: dort gilt dieser Wert je Grad in beide Richtungen, Ursprung 52.3884 4.5405.
KARTE=gsi (Umgebungsvariable) nimmt das amtliche Luftbild Japans, ZOOM=18 eine gröbere Stufe (Japan hat bei Esri nur 18).
Linien: weiß Fahrbahnrand, cyan Absperrung im Spiel. Farbleisten unter jeder Zeile: Belag im Spiel links und rechts (gelb Kies, grau Asphalt, grün Wiese, rot Randstein)."""
import os,sys,io,json,math,re,urllib.request
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
# WAYBACK=27982 (Umgebungsvariable) nimmt eine ältere Aufnahme (hier April 2025), wenn die aktuelle Wolken zeigt; Nummern: waybackconfig.json von Esri
BASIS='https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/'+os.environ['WAYBACK'] if os.environ.get('WAYBACK') else 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile'
A=json.loads(re.search(r'ABROLL(.*?)ENDE',open(sys.argv[1]).read().replace('\\"','"'),re.S).group(1)); la,lo=float(sys.argv[2]),float(sys.argv[3]); ziel=sys.argv[4]
V=json.load(open(sys.argv[5])) if len(sys.argv)>5 else [[0,0]]
z=int(os.environ.get('ZOOM',19)); n=2**z*256; mg=float(os.environ.get('GRAD',0)); mx,my=(mg or 111320)*math.cos(math.radians(la)),mg or 110574; T={}
def px(x,y): a=la-y/my; return (lo+x/mx+180)/360*n,(1-math.asinh(math.tan(math.radians(a)))/math.pi)/2*n
S=np.array([a[0] for a in A]); L=S[-1]+4; Q=45; F=3.2; W,H=int(500*F),int(2*Q*F)
f=lambda k,s: np.interp(s,S,[a[k] for a in A]); s=np.arange(0,math.ceil(L/500)*500,1/F); q=np.linspace(-Q,Q,H); sm=np.minimum(s,S[-1])
ox=np.interp(sm,[v[0] for v in V],[v[1] for v in V]); X=f(1,sm)+f(3,sm)*(q[:,None]+ox); Y=f(2,sm)+f(4,sm)*(q[:,None]+ox)
U=((lo+X/mx+180)/360*n).astype(int); La=np.radians(la-Y/my); Vv=((1-np.arcsinh(np.tan(La))/math.pi)/2*n).astype(int)
K=set(map(tuple,np.unique(np.stack([(U//256).ravel(),(Vv//256).ravel()],1),axis=0)))
def h(t):
    for _ in range(4):
        try: return t,np.array(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request((f'https://cyberjapandata.gsi.go.jp/xyz/seamlessphoto/{z}/{t[0]}/{t[1]}.jpg' if os.environ.get('KARTE')=='gsi' else BASIS+f'/{z}/{t[1]}/{t[0]}'),headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read())).convert('RGB'))
        except Exception: pass
    return t,np.zeros((256,256,3),np.uint8)
B=np.zeros((H,len(s),3),np.uint8)
with ThreadPoolExecutor(8) as ex:
    for t,i in ex.map(h,K):
        m=(U//256==t[0])&(Vv//256==t[1]); B[m]=i[Vv[m]%256,U[m]%256]
FB=dict(r=(40,40,40),k=(220,30,30),a=(150,150,150),w=(40,150,40),s=(240,220,120)); FB['-']=(0,0,0); FB['?']=(255,0,255)
Z=math.ceil(L/500); HB=30; R=[]
for r in range(Z):
    I=Image.new('RGB',(W,H+2*HB+4)); I.paste(Image.fromarray(B[:,r*W:(r+1)*W]),(0,HB)); D=ImageDraw.Draw(I)
    for a in A:
        x=(a[0]-r*500)*F
        if x<-4 or x>=W: continue
        for sd,w in ((-1,a[6]),(1,a[7])):
            for v,c in ((a[5],(255,255,255)),(w,(0,255,255))):
                if v<Q: y=HB+(sd*v+Q)*F; D.line([x,y,x+(4*F if c[0]==0 else 5),y],fill=c)
        b=a[8]; m=len(b)//2
        for j in range(m+1): y=HB-j*30/m; D.rectangle([x,y-2,x+4*F,y],fill=FB[b[m-j]]); y=HB+H+2+j*30/m; D.rectangle([x,y,x+4*F,y+2],fill=FB[b[m+j]])
    for k in range(0,500,50): D.text((k*F+2,HB+H//2-6),str(r*500+k),fill='yellow'); D.line([k*F,HB+H//2-5,k*F,HB+H//2+5],fill='yellow')
    R.append(I)
for k in range(0,Z,5):
    G=Image.new('RGB',(W,(H+2*HB+4)*min(5,Z-k)))
    for j,I in enumerate(R[k:k+5]): G.paste(I,(0,j*(H+2*HB+4)))
    G.save(f'{ziel}_{k//5}.jpg',quality=88)
