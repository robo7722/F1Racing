import json,numpy as np,cv2
S='/tmp/sil/'; F=4
x0,z0,w,h=json.load(open(S+'sil_karte.json')); B=cv2.imread(S+'sil_karte.png'); A=np.array([a[:5] for a in json.loads(open(S+'sil_neu.txt').read()[6:-4])])
s=open('/home/user/F1Racing/index.html',encoding='utf8').read();i=s.index('{"gb-1948":')+11;a,_=json.JSONDecoder().raw_decode(s[i:]); HP=np.array(a['pts']);HW=np.array(a['hw'])
px=lambda P:np.round((np.asarray(P)-[x0,z0])*F).astype(np.int32)
bahn=np.zeros((h,w),np.uint8)
for k in range(len(HP)): cv2.line(bahn,tuple(map(int,px(HP[k]))),tuple(map(int,px(HP[(k+1)%len(HP)]))),255,int(round(HW[k]*2*F)))
bar=np.zeros((h,w),np.uint8)
for o in json.load(open(S+'sil_osm.json')):
    if o['t'].get('barrier') in('wall','fence','guard_rail'): cv2.polylines(bar,[px(o['p'])],False,255,3)
ZU=[[(535,172),(610,163),(740,150),(888,134),(945,130)],[(945,140),(948,205),(965,178)],[(507,305),(514,313)],[(862,588),(902,610)],
[(862,922),(878,923),(900,940),(912,960),(920,975),(933,996),(1000,1009),(1007,988),(1018,965)],[(1018,965),(1055,985)],[(1000,1009),(1033,1037)],[(1047,738),(1052,765),(1054,800),(1047,870)],[(1080,752),(1072,770),(1072,812),(1064,900)],[(420,1028),(438,1045),(452,1014)],[(216,1353),(228,1325),(425,1035)]]
bar[bahn>0]=0
for z in ZU: cv2.polylines(bar,[np.array(z,np.int32)*F],False,255,3)
r=int(6.5*F); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); zu=cv2.dilate(bar,K); zu[bahn>0]=0
frei=((zu==0)*255).astype(np.uint8); frei[B.max(2)==0]=0
n,L=cv2.connectedComponents(frei,connectivity=4); c=px(HP[0]); reg=(L==L[c[1],c[0]]).astype(np.uint8)*255
reg=cv2.dilate(reg,K); reg[bar>0]=0
# nur Teil wieder zusammenhaengend mit Strecke
n,L=cv2.connectedComponents(reg,connectivity=4); reg=(L==L[c[1],c[0]]).astype(np.uint8)*255
lab=cv2.cvtColor(cv2.bilateralFilter(B,9,30,9),cv2.COLOR_BGR2LAB).astype(int); Lx,a_,b_=lab[...,0],lab[...,1]-128,lab[...,2]-128
kies=((Lx>150)&(b_>9)&(b_<30)&(a_>-1)).astype(np.uint8)*255
asph=((a_<11)&(b_<9.5+np.clip(a_,-4,4)*.9)&(b_>-14)&(Lx>25)&(Lx<150)&(a_>-4)).astype(np.uint8)*255
E=lambda d:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d))
def sauber(m,mi):
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,E(9)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,E(21)); n,L,st,_=cv2.connectedComponentsWithStats(m)
    for k in range(1,n):
        if st[k,4]<mi*F*F: m[L==k]=0
    n,L,st,_=cv2.connectedComponentsWithStats(255-m)
    for k in range(1,n):
        if st[k,4]<mi*F*F: m[L==k]=255
    return m
nah=cv2.dilate(bahn,E(2*88*F//4+1))  # rund 44 m
innen=(reg>0)
kies=sauber(np.where(innen,kies,0).astype(np.uint8),60); asph=sauber(np.where(innen|(bahn>0),asph,0).astype(np.uint8),60); asph[bahn>0]=255
np.savez_compressed(S+'sil_seg.npz',bahn=bahn,bar=bar,reg=reg,kies=kies,asph=asph)
V=(B*.55).astype(np.uint8); V[reg>0]=B[reg>0]; V[kies>0]=(V[kies>0]*.5+np.array([0,160,255])*.5); V[(asph>0)]=(V[asph>0]*.5+np.array([255,60,60])*.5); V[bahn>0]=(60,60,60); V[bar>0]=(255,255,255)
for m in range(0,5858,100): k=int(m/4); p=px(A[k,1:3]); cv2.putText(V,str(m),(int(p[0])-30,int(p[1])),0,1.2,(0,255,255),3)
cv2.imwrite(S+'sil_segb.png',V); cv2.imwrite(S+'sil_segk.jpg',cv2.resize(V,None,fx=.25,fy=.25,interpolation=3))
