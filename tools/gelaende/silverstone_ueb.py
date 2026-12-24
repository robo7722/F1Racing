import cv2,json,numpy as np,sys,subprocess
S='/tmp/sil/';x0,z0=-199.077,-1304.150
B=cv2.imread(S+'sil_karte25.png')
if len(sys.argv)<9 or sys.argv[8]!='r':
    s=open('/home/user/F1Racing/index.html').read();t=s[s.index('const SIL_RAND'):];t=t[:t.index('const ZAN_FLAECHE')]
    d=json.loads(subprocess.run(['node','-e',t+';console.log(JSON.stringify([SIL_RAND,SIL_FREI,SIL_REIF,SIL_FLAECHE]))'],capture_output=True,text=True).stdout)
    g=lambda P:((np.array(P)-[x0,z0])*4).astype(np.int32)
    for f,_,P in d[3]: cv2.polylines(B,[g(P)],True,{'a':(255,160,0),'k':(0,220,255),'ct':(0,255,0)}.get(f,(255,0,255)),3)
    for q,a,b,_,P in d[1]: cv2.polylines(B,[g(P)],False,(0,0,255),4)
    A=np.array([r[:8] for r in json.loads(open(S+'sil_wand.txt').read().split('ABROLL')[1].split('ENDE')[0])],object)
    for r in A:
        for q,l in((-1,r[6]),(1,r[7])): cv2.circle(B,tuple(int(v) for v in g([r[1]+r[3]*l*q,r[2]+r[4]*l*q])),5,(255,0,255),-1)
n,x,y,w,h,f=sys.argv[1],*map(int,sys.argv[2:6]),float(sys.argv[6])
I=cv2.resize(B[y*4:(y+h)*4,x*4:(x+w)*4],None,fx=f/4,fy=f/4,interpolation=cv2.INTER_AREA)
for k in range(0,w,50):cv2.putText(I,str(x+k),(int(k*f),12),0,.45,(255,255,255),1)
for k in range(0,h,50):cv2.putText(I,str(y+k),(0,int(k*f)+4),0,.45,(255,255,255),1)
cv2.imwrite(S+n,I,[1,90])
