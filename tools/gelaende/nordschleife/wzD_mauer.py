import numpy as np,json,math
from PIL import Image,ImageDraw
from scipy.ndimage import maximum_filter,map_coordinates
Q=np.load('wzD_osm/burg_dom.npz'); S,H=Q['S'],Q['H']; C0=517.05; M=maximum_filter(S,size=5)   # 1,25-m-Fenster
at=lambda A,x,z:float(map_coordinates(A,[[(z-1610)*4],[(x+720)*4]],order=0)[0]); w=lambda p:(p[0]/16-720,p[1]/16+1610)
W={ # Name: (Dicke, Mindesthöhe über Boden, Punkte im DOM-Bild)
 'nord1':(1.2,2.5,[(372,352),(474,354),(478,394),(640,386),(690,378),(735,336),(765,312)]),
 'ring_no1':(1.1,1.2,[(845,350),(1068,445)]),'ring_no2':(1.1,1.2,[(1140,488),(1335,580)]),'ring_no3':(1.1,1.2,[(1405,622),(1600,745)]),
 'tor1':(1.4,3,[(1605,768),(1530,878)]),'tor2':(1.2,2.0,[(1530,878),(1492,1010),(1445,1185)]),
 'ring_s1':(1.2,1.5,[(1400,1228),(1262,1184),(1150,1130),(1050,1082),(940,1072),(810,1052),(724,1040)]),
 'ring_w':(1.2,1.2,[(632,980),(520,848),(440,762),(355,675),(272,592)]),'ring_w2':(1.2,1.0,[(272,592),(276,540),(300,466),(326,376)]),
 'don_n':(1.7,4,[(484,478),(560,472),(640,468),(716,458)]),'don_w':(1.7,4,[(484,478),(488,550),(520,616),(562,700),(604,762),(680,850),(742,912),(806,952)]),
 'don_o':(1.5,3,[(716,458),(700,560),(688,612),(614,640)]),'don_no':(1.5,3,[(716,458),(756,402),(792,356)]),'don_i':(1.0,2,[(540,484),(548,560),(600,634)]),
 'pal_n':(1.3,2,[(770,482),(900,530),(1060,602),(1132,684)]),'pal_s':(1.2,1.6,[(690,612),(760,658),(840,694),(918,738)]),'zwing':(1.0,1,[(940,472),(1090,555),(1240,640)]),
 'ost_n':(1.4,4,[(1132,684),(1190,704),(1240,748)]),'ost_i':(1.1,2,[(1240,748),(1340,790),(1452,838)]),'ost_t':(1.3,3,[(1452,838),(1500,850),(1530,878)]),
 'ost_o':(1.5,3.5,[(1470,868),(1432,950),(1396,1040),(1362,1100)]),'ost_s':(1.5,3.5,[(1362,1100),(1270,1068),(1190,1052)]),'bf_s':(1.3,2,[(1190,1052),(1070,988),(980,1004),(806,990),(792,955)]),'ost_q':(1.0,1.5,[(1284,962),(1250,1036)]),
 'tr1':(1.0,1.2,[(806,952),(790,1030)]),'garten':(1.0,1.2,[(208,840),(76,1050)]) }
o=[];I=Image.open('wzD/dom.jpg'); d=ImageDraw.Draw(I)
for n,(dk,mi,L) in W.items():
    L=[w(p) for p in L]; q=[]
    for k,(a,b) in enumerate(zip(L[:-1],L[1:])):
        l=math.hypot(b[0]-a[0],b[1]-a[1]); m=max(1,round(l/1.15))
        for i in range(m+(k==len(L)-2)): 
            t=i/m; x,z=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; top=at(M,x,z); g=at(H,x,z); top=max(top,g+mi); top=min(top,g+14); bd=math.hypot(x+659.5,z-1664.6); top=min(top,g+2.2+.8*math.sin(x*1.3)) if n=='bf_s' and bd<11 else min(top,g+2.6) if bd<9.5 else top; q+=[round((x+720)*10),round((z-1600)*10),round((top-C0)*10)]
    TU=((-699,1631,2.5),(-670,1628,3.7),(-651,1638,2.5),(-634.4,1647.2,2.5),(-618.8,1657,1.8),(-678.6,1676.2,3.9),(-629.4,1688.4,3)); K=[[q[i]/10-720,q[i+1]/10+1600,q[i+2]] for i in range(0,len(q),3)]; frei=[all(math.hypot(a-x,b-z)>r+1.6 for x,z,r in TU) for a,b,_ in K]
    for i in range(len(K)):   # am Turm misst das Modell den Turm mit: Höhe des nächsten freien Mauerpunkts nehmen
        if not frei[i] and any(frei): j=min((abs(k-i),k) for k in range(len(K)) if frei[k])[1]; q[i*3+2]=min(q[i*3+2],K[j][2]+3)
    if n.startswith('ring'):   # erhaltene Ringmauer: gerade Oberkante
        t=np.array(q[2::3],float); m=[float(np.median(t[max(0,i-4):i+5])) for i in range(len(t))]; m=[np.mean(m[max(0,i-2):i+3]) for i in range(len(m))]; q[2::3]=[int(round(v)) for v in m]
    o.append([n,dk,q]); T=q[2::3]; print(n,len(T),'Höhe',min(T)/10,max(T)/10); d.line([((x/10)*16,(z/10-10)*16) for x,z in zip(q[0::3],q[1::3])],fill='red',width=3)
I.save('wzD/dom_m.jpg'); json.dump(o,open('wzD_osm/mauer.json','w'),separators=(',',':')); print(len(json.dumps(o)))
for n,x,z,r in(('T1',-699,1631,2.5),('T2',-670,1628,3.6),('T3',-651,1638,2.5),('T4',-634.4,1647.2,2.5),('Tor',-618.8,1657,1.5),('T5',-678.6,1676.2,3.9),('T6',-629.4,1688.4,3),('BF',-659.5,1664.6,4.5)):
    ii=slice(int((z-1610-r)*4),int((z-1610+r)*4)),slice(int((x+720-r)*4),int((x+720+r)*4)); print(n,'max',S[ii].max()-C0,'Boden',H[ii].min()-C0,H[ii].max()-C0,'rand',np.percentile(S[ii],30)-C0)
