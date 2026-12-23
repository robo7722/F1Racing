# publikum_faerben.py quelle maske ziel : färbt grelle, gleichfarbige Hemden und Fahnen im Publikumsbild je Person um (Teamfarben, gedeckte Töne); Falten und Licht bleiben erhalten
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); m=np.asarray(Image.open(sys.argv[2]).convert('L'))>110
hsv=np.asarray(Image.fromarray(a.astype('uint8')).convert('HSV')).astype(float); h=hsv[...,0]*360/255; s=hsv[...,1]/255; v=hsv[...,2]
# je Farbe: sicherer Kern, großzügiger Rand (Schatten und Falten)
ART={'g':((h>115)&(h<170)&(s>.5)&(v>60),(h>95)&(h<185)&(s>.22)&(v>18),1.0),
     'r':(((h<8)|(h>350))&(s>.8)&(v>120),((h<9)|(h>345))&(s>.72)&(v>40),.5),
     'o':((h>14)&(h<26)&(s>.85)&(v>210),(h>10)&(h<30)&(s>.8)&(v>150),0)}   # Blau bleibt: Jeans hätten denselben Ton
T=[(28,36,66),(222,222,220),(34,34,38),(128,134,142),(20,58,112),(186,30,36),(226,122,40),(70,78,70),(196,186,166),(18,104,98),(60,66,84),(206,208,214),(96,34,44),(150,168,190)]
rng=np.random.default_rng(11); aus=a.copy(); n0=0; letzte=-1
for art,(kern,rand,anteil) in ART.items():
    R=rand&m; L,n=nd.label(R,np.ones((3,3))); ok=np.bincount(L[kern&R],minlength=n+1)>250; ok[0]=False
    teile=[]                                      # Teile einer Person (Arme trennen das Hemd) zusammenfassen
    for k,sl in enumerate(nd.find_objects(L),1):
        q=L[sl]==k; f=q.sum()
        if f<40: continue
        cy,cx=nd.center_of_mass(q); teile.append((k,cx+sl[1].start,cy+sl[0].start,f,ok[k]))
    haupt=sorted([t for t in teile if t[4]],key=lambda t:-t[3]); gr=[]
    for t in haupt:
        g=next((g for g in gr if abs(g[0][1]-t[1])<46 and abs(g[0][2]-t[2])<75),None)
        if g: g.append(t)
        else: gr.append([t])
    for t in teile:
        if not t[4]:
            g=min(gr,key=lambda g:abs(g[0][1]-t[1])+abs(g[0][2]-t[2]),default=None)
            if g and abs(g[0][1]-t[1])<46 and abs(g[0][2]-t[2])<60: g.append(t)
    for g in gr:
        if rng.random()>anteil: continue
        z=int(rng.integers(len(T)))
        while z==letzte: z=int(rng.integers(len(T)))
        letzte=z; t=np.array(T[z],float); q=np.isin(L,[x[0] for x in g]); l=a@[.3,.59,.11]; f=np.clip(l/np.median(l[q]),.3,1.7); f=1+(f-1)*(.75 if t.mean()>90 else 1.1)
        w=nd.gaussian_filter(nd.binary_dilation(q).astype(float),.7)[...,None]; aus=aus*(1-w)+np.clip(t*f[...,None],0,255)*w; n0+=1
i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); aus=np.where(m[...,None],aus,nd.gaussian_filter(aus[i[0],i[1]],(6,6,0)))   # Rand mit Nachbarfarbe füllen, sonst farbiger Saum in den Mip-Stufen
Image.fromarray(aus.round().astype('uint8')).save(sys.argv[3],quality=90); print(n0,'Personen/Fahnen umgefärbt')
