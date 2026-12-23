# zelte.py strecke roh1.png [roh2.png …] : helle Zelte, Lkw und Container im Fahrerlager aus dem Luftbild (luftbild.py mit ROH=…) als Rechtecke [x, z, Winkel, Länge, Breite] in Spielkoordinaten
# Häuser aus umfeld.json fallen weg. Ausgabe: zelte_<strecke>.json im Kartenordner und Kontrollbild <roh>.zelte.png
import sys,json,math,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; k=sys.argv[1]; A=[]
try: H=json.load(open(S+'umfeld.json'))[k]['g']
except Exception as e: H=[]; print('keine Häuser:',e)
def imhaus(x,z):
    for h in H:
        a,b,w,l,t=h[:5]; c,s=math.cos(w),math.sin(w); u,v=(x-a)*c+(z-b)*s,-(x-a)*s+(z-b)*c
        if abs(u)<l/2+1 and abs(v)<t/2+1: return True
    return False
for f in sys.argv[2:]:
    X,Z,R=json.load(open(f+'.json')); im=Image.open(f).convert('RGB'); a=np.asarray(im).astype(int); m=2*R/a.shape[0]; hell=(a.min(2)>178)&(a.max(2)-a.min(2)<34); hell=nd.binary_opening(hell,iterations=2); L,n=nd.label(hell); d=ImageDraw.Draw(im); nn=0
    for i,sl in enumerate(nd.find_objects(L),1):
        q=np.argwhere(L[sl]==i); ar=len(q)*m*m
        if ar<22 or ar>1500: continue
        y,x=q[:,0]+sl[0].start,q[:,1]+sl[1].start; P=np.c_[x,y].astype(float); best=None
        for w in np.arange(0,90,3)*math.pi/180:
            c,s=math.cos(w),math.sin(w); u,v=P@[c,s],P@[-s,c]; fl=(np.ptp(u)+1)*(np.ptp(v)+1)
            if best is None or fl<best[0]: best=(fl,w,(u.min()+u.max())/2,(v.min()+v.max())/2,np.ptp(u)+1,np.ptp(v)+1)
        fl,w,u,v,l,b=best
        if len(q)/fl<.68: continue
        c,s=math.cos(w),math.sin(w); px,py=u*c-v*s,u*s+v*c; l*=m; b*=m
        if b>l: l,b,w=b,l,w+math.pi/2
        if b<2 or l/b>9: continue
        x0,z0=X-R+px*m,Z-R+py*m
        if imhaus(x0,z0) or any(math.hypot(x0-o[0],z0-o[1])<min(b,o[4])*.7+1 for o in A): continue
        A.append([round(x0,1),round(z0,1),round(w,2),round(l,1),round(b,1)]); nn+=1; c,s=math.cos(w),math.sin(w); e=[(px+(p*l/2*c-r*b/2*s)/m,py+(p*l/2*s+r*b/2*c)/m) for p,r in ((-1,-1),(1,-1),(1,1),(-1,1))]; d.line(e+[e[0]],fill=(255,0,200),width=2)
    im.save(f+'.zelte.png'); print(f[-20:],nn)
json.dump(A,open(S+f'zelte_{k}.json','w')); print(k,len(A),len(json.dumps(A,separators=(',',':'))))
