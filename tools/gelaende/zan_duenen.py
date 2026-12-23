# zan_duenen.py : Bodenkarte Zandvoort berichtigen. Der Farbklassifikator hält hellen Dünensand für Asphalt; befestigt ist nur, was innerhalb der am Luftbild abgelesenen Umrisse liegt.
# Außerhalb: heller Boden = Sandspur, sonst Dünengras. Danach boden_packen.py. Umrisse in Spielmetern.
import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/'; x0,z0,B=json.load(open(S+'osm/boden_zan.json')); a=np.asarray(Image.open(S+'boden_zan_alt.png').convert('RGB'))>127; V=np.asarray(Image.open(S+'boden_zan.jpg').convert('RGB').crop((0,0,1024,1024)),float)
w=lambda L:[((x-165)/.78,(y-423)/.78) for x,y in L]
U=[w(q) for q in ([(215,110),(265,125),(235,230),(185,330),(130,470),(105,580),(75,640),(55,560),(30,640),(5,640),(5,560),(60,520),(100,420),(140,320),(195,200)],
 [(290,130),(325,180),(305,260),(290,350),(215,385),(205,360),(250,250),(270,160)],
 [(170,450),(200,470),(290,450),(350,420),(430,430),(430,470),(320,520),(300,500),(245,500),(235,590),(245,660),(215,665),(210,735),(150,690),(120,650),(130,560),(150,500)],
 [(270,590),(330,560),(500,500),(510,520),(400,550),(290,610)],[(615,475),(690,475),(715,500),(690,535),(620,530)])]
M=Image.new('L',(1024,1024)); d=ImageDraw.Draw(M)
for P in U: d.polygon([((x-x0)/B*1024,(z-z0)/B*1024) for x,z in P],fill=1)
M=np.asarray(M)>0; l=nd.gaussian_filter(V.mean(-1),.9); warm=nd.gaussian_filter(V[...,0]-V[...,2],1.2); wald=a[...,1]&~M; fest=M&~a[...,1]
# Drohnenfoto (tools/vorlagen/zan/p2_zan.jpg): Dünengras überwiegt, Sand nur in schmalen Spuren, bis 32 m neben der Strecke immer Gras
import os,sys; P=os.getcwd(); os.chdir(S+'osm'); sys.path.insert(0,'.'); sys.argv=['x','mapzen','0']; import reg; G=np.array(reg.reg('zan')[1],float); os.chdir(P)
T=Image.new('L',(1024,1024)); ImageDraw.Draw(T).line([((x-x0)/B*1024,(z-z0)/B*1024) for x,z in np.r_[G,G[:1]]],fill=1,width=int(64/B*1024),joint='curve'); T=np.asarray(T)>0
sand=~M&~wald&~T&(l>196)&(warm>9); L,n=nd.label(sand); g=nd.sum(sand,L,range(1,n+1)); sand=np.isin(L,1+np.where(g>10)[0])&sand
o=np.stack([sand,wald,fest],-1).astype('uint8')*255; Image.fromarray(o).save(S+'osm/boden_zan.png'); R=Image.new('RGB',(2048,1024)); R.paste(Image.fromarray(V.astype('uint8')),(0,0)); R.paste(Image.fromarray(o),(1024,0)); R.save(S+'teil.jpg'); print('Sand/Wald/befestigt',[round(float(v.mean()),3) for v in (sand,wald,fest)],'vorher',a.mean((0,1)).round(3))
