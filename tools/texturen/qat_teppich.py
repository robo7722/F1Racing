# Gemalte Teppiche und Ornamentband am Lusail International Circuit (Katar) als Bildtafel:
# acht Reihen zu 28 m, 4096 px = 448 m Streckenlänge. Eigene Zeichnung nach dem Luftbild (Rauten, Balken, Farbwolken), keine Bildteile übernommen.
# Aufruf: python tools/texturen/qat_teppich.py  ->  textures/wz_qat_teppich.jpg
import numpy as np, cv2, os
S=2; PX=4096/448*S; RH=256*S; W=4096*S; rng=np.random.default_rng(7)
CREME=(224,218,180); DU=(38,46,64); HB=(104,176,224); BL=(60,88,150); GR=(62,138,66); GD=(34,66,58); RO=(232,92,98); RS=(214,150,190); OR=(240,150,112); BB=(52,82,176)
# Name: Reihe, x0 (m in der Reihe), m von, m bis, Kern von/bis, Kernmitte, halbe Höhe, Farben, Weichheit
T={'k12a':(0,0,3516,3964,3668,3972,24.6,9.2,'bg'),'k12b':(1,0,3964,4174,3668,3972,22.2,8.8,'bg'),'k9':(1,214,2626,2858,2702,2784,20.7,6.2,'bn'),
'k4':(2,0,1450,1764,1536,1660,24.8,9.6,'rb'),'k6':(2,318,1946,2067,1950,2008,23.5,8.4,'rb'),'k1':(3,0,463,728,484,612,26.5,10.2,'gb'),
'k10':(4,0,2886,3112,2942,3042,23.2,9.4,'gn'),'k15':(5,0,4244,4466,4294,4400,22.5,8.8,'bn'),'k16':(5,226,4690,4898,4706,4792,25,10.5,'gb')}
F={'bg':(DU,HB,GR,DU,HB),'bn':(DU,HB,DU,BL,HB),'rb':(RO,HB,DU,RS,HB),'gb':(BB,GR,DU,BB,GR),'gn':(GD,GR,DU,GD,GR)}   # dunkel, hell, Rand, Zellen, Balken
B=np.zeros((2048*S,W,3),np.float32); B[:]=CREME
def poly(A,P,c): cv2.fillPoly(A,[np.int32(np.round(np.array(P)*16))],[float(v) for v in c],cv2.LINE_AA,4)
for n,(r,x0,a,b,k0,k1,lc,hk,fs) in T.items():
    X0=int(x0*PX); X1=min(W,int((x0+b-a)*PX)); Y0=r*RH; A=np.zeros((RH,X1-X0,3),np.float32); A[:]=CREME; h,w=A.shape[:2]
    m=a+(np.arange(w)+.5)/PX; l=8+(np.arange(h)+.5)/PX; M,Lq=np.meshgrid(m,l); dun,hel,rand,zel,bal=F[fs]
    rs=np.random.default_rng(sum(map(ord,n[:3]))); lcm=lambda mm: lc if n[:3]!='k12' else np.interp(mm,[3516,3700,3972,4174],[25.4,25.4,21.8,21.4])
    # Farbwolken
    Wk=np.zeros((h,w),np.float32)
    for q in range(int((b-a)/9)):
        mm=rs.uniform(a,b); ll=rs.uniform(12,34); 
        if k0-8<mm<k1+8: continue
        cv2.ellipse(Wk,(int((mm-a)*PX),int((ll-8)*PX)),(int(rs.uniform(2,9)*PX),int(rs.uniform(.5,1.1)*PX)),0,0,360,float(rs.uniform(.4,.9)),-1)
    Wk=cv2.GaussianBlur(Wk,(0,0),.7*PX)[...,None]; A[:]=A*(1-Wk)+np.array(OR if fs!='rb' else RO,np.float32)*Wk
    # Balken und einzelne Rauten
    def balken(mm,ll,la,c,hh=.8): P=[(mm-la,ll),(mm-la+1.6,ll-hh),(mm+la-1.6,ll-hh),(mm+la,ll),(mm+la-1.6,ll+hh),(mm-la+1.6,ll+hh)]; poly(A,[((x-a)*PX,(y-8)*PX) for x,y in P],c)
    def raute(mm,ll,c,u=1.9,v=.95): poly(A,[((x-a)*PX,(y-8)*PX) for x,y in((mm-u,ll),(mm,ll-v),(mm+u,ll),(mm,ll+v))],c)
    be=[]
    for q in range(int((b-a)*.55)):
        s=rs.random(); nahe=rs.random()<.72; mm=(k0-rs.exponential(26) if s<.5 else k1+rs.exponential(26)) if nahe else rs.uniform(a+6,b-6); la=rs.uniform(4,13); ll=lcm(mm)+round(rs.uniform(-hk-2,hk+2)/1.9)*1.9
        if mm+la>k0-1 and mm-la<k1+1 or mm<a+4 or mm>b-4 or any(abs(ll-q2)<1.2 and abs(mm-p2)<la+l2+1.5 for p2,q2,l2 in be): continue
        be.append((mm,ll,la)); balken(mm,ll,la,[bal,bal,DU,hel if fs!='rb' else HB,DU][rs.integers(5)],rs.uniform(.65,1))
    for q in range(int((b-a)*1.5)):
        mm=k0-rs.exponential(24) if rs.random()<.5 else k1+rs.exponential(24)
        if k0<mm<k1 or mm<a+2 or mm>b-2: continue
        ll=lcm(mm)+round(rs.uniform(-hk-1.5,hk+1.5)/1.9)*1.9
        if any(abs(ll-q2)<1.8 and abs(mm-p2)<l2+2.2 for p2,q2,l2 in be): continue
        raute(round(mm/3.8)*3.8,ll,[DU,DU,zel,bal][rs.integers(4)])
    # Kern
    LC=np.interp(M[0],[k0,k1],[lcm(k0),lcm(k1)])[None]; D=Lq-LC; ad=np.abs(D); per=22.; mitte=(k0+k1)/2
    g=(M-mitte)/per; i=np.round(g); dm=np.abs(g-i)*per; g2=np.floor(g)+.5; d2=np.abs(g-g2)*per
    rb=dm/8.4+ad/5.6; rk=d2/5.2+ad/3.3; inn=hk-3.6
    def tri(x,p): return np.abs((x/p)%1-.5)*2
    K=np.where((rb<.17)|((rb>.42)&(rb<.72)),0,1); K=np.where((rb>.72)&(rb<1),1,K); K=np.where((rb>1)&(rb<1.26),0,K)
    kl=(rk<1)&(rb>1.02); K=np.where(kl,np.where(rk<.36,0,np.where(rk<.66,1,0)),K)
    zz=ad>inn+1.0-1.0*tri(M,3.8); K=np.where(zz,2,K)
    p=np.floor(M/3.8+D/1.9); q=np.floor(M/3.8-D/1.9); K=np.where(zz&((p+q)%2==0),3,K)
    zr=ad>hk-1.1*tri(M,3.8); K=np.where(zr,4,K)
    C=np.array([dun,hel,dun if fs!='rb' else RS,hel if fs not in('gb',) else GR,rand],np.float32)
    if fs=='rb': C[3]=np.array((150,140,205))
    if n in('k1','k16'): C[0]=np.array((52,96,150)); C[2]=np.array((48,88,140)); C[3]=np.array((58,128,92))
    eS=np.minimum(M-k0,k1-M)+2.2*tri(D,3.8)*1.6; K=np.where((eS<7)&(K<2),0,K)   # einfarbiger Abschluss
    G=C[K]
    if fs=='rb':   # rote Enden
        e=np.clip(1-np.minimum(M-k0,k1-M)/14,0,1)[...,None]*.85; rot=(K==0)|(K==1); G=np.where(rot[...,None],G*(1-e)+np.array(RO,np.float32)*e,G)
    if fs in('gb','rb'): G=cv2.GaussianBlur(G,(0,0),.28*PX)
    innen=(M>k0)&(M<k1)&(ad<hk+.05)
    # Auflösung an den Enden: Rautenzellen fallen nach und nach weg
    hz=np.abs(np.sin(p*12.9898+q*78.233+lc)*43758.5453)%1; ausl=np.maximum(k0-M,M-k1); ende=(ausl>-9)&(ausl<12)&(ad<hk); bleib=hz>(ausl+9)/21
    mask=np.where(ende,bleib,innen)
    if n=='k1': oben=np.interp(M[0],[484,496,574,590,612],[30,35.2,35.2,30.5,23.4]); unten=np.interp(M[0],[484,500,520,545,570,612],[31,25,19.5,16.2,15,14.6]); mask=mask&(Lq<oben)&(Lq>unten); rq=np.minimum(oben-Lq,Lq-unten)
    elif n=='k16': oben=np.interp(M[0],[4706,4716,4758,4776,4792],[24,34.6,34.6,28,21.5]); unten=np.full(w,15.); mask=mask&(Lq<oben)&(Lq>unten); rq=np.minimum(oben-Lq,Lq-unten)
    else: rq=None
    if rq is not None: G=np.where((rq<1.5+1.0*tri(M,3.8))[...,None],np.array(DU,np.float32),G)
    if fs=='bg':   # grüner Saum außen, dunkle Zellen innen
        aus=(M>k0-6)&(M<k1+10)&(ad>hk-.9*tri(M,3.8))&(ad<hk+2.6-1.0*tri(M+1.9,3.8)); G=np.where(aus[...,None],np.array(GR,np.float32),np.where((K==4)[...,None],np.array(DU,np.float32),G)); mask=mask|aus
    A=np.where(mask[...,None],G,A); B[Y0:Y0+RH,X0:X1]=A
# Ornamentband (Reihe 6): 112 m lang, 8 m breit, beige mit blau-weißem Wellenmuster und orangen Längsstreifen
w=int(112*PX); h=int(8*PX); y=6*RH; M,Lq=np.meshgrid((np.arange(w)+.5)/PX,(np.arange(h)+.5)/PX); O=np.zeros((h,w,3),np.float32); O[:]=(214,204,176)
t=(M/7)%1; wv=1.05*np.sin(2*np.pi*M/7); d=np.abs(Lq-3.1-wv); O[d<.62]=(236,236,230); O[d<.36]=(58,92,168); d=np.abs(Lq-3.1+wv); O[(d<.5)]=(236,236,230); O[d<.26]=(92,150,206)
c=np.abs(((M/7*2)%1)-.5)*3.5/.75+np.abs(Lq-3.1)/.55; O[c<1]=(58,92,168); O[c<.5]=(236,236,230)
O[(Lq>.35)&(Lq<.8)]=(232,122,72); O[(Lq>5.2)&(Lq<5.65)]=(232,122,72); O[(Lq>5.9)&(Lq<6.1)]=(58,92,168); O[Lq>7.2]=(232,122,72); B[y:y+h,:w]=O
B=cv2.resize(B,(4096,2048),interpolation=cv2.INTER_AREA)
# Abrieb und Belagskorn, sehr schwach
N=cv2.GaussianBlur(rng.normal(0,1,(2048,4096)).astype(np.float32),(0,0),14); N/=N.std(); B*=(1+N*.018)[...,None]; B*=(1+rng.normal(0,.022,(2048,4096)).astype(np.float32))[...,None]
z=os.path.join(os.path.dirname(__file__),'..','..','textures','wz_qat_teppich.jpg'); cv2.imwrite(z,cv2.cvtColor(np.clip(B,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,82]); print(os.path.getsize(z)//1024,'KB')
