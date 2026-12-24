import cv2,numpy as np,re,sys,math
S='/tmp/sil/';x0,z0=-199.077,-1304.150
C=eval(re.search(r'C=(\[\[.*?\]\]);',open(S+'sil_top.js').read())[1])
K=cv2.imread(S+'sil_karte.png');K=cv2.resize(K,None,fx=.5,fy=.5,interpolation=3);F=2
M=np.zeros_like(K);D=np.full(K.shape[:2],1e9,np.float32)
for k,(x,z) in enumerate(C):
    I=cv2.imread(f'/home/user/F1Racing/qc-reports/dauer/sil/t{k:02d}.jpg');h,w=I.shape[:2];s=2*300*math.tan(math.radians(59.975887931825824/2))/h*F
    A=np.float32([[s,0,(x-x0)*F-w/2*s],[0,s,(z-z0)*F-h/2*s]]);W=cv2.warpAffine(I,A,(K.shape[1],K.shape[0]));m=cv2.warpAffine(np.ones((h,w),np.uint8),A,(K.shape[1],K.shape[0]))
    yy,xx=np.mgrid[0:K.shape[0],0:K.shape[1]];d=np.hypot((xx/F+x0-x)/1.6,yy/F+z0-z).astype(np.float32);u=(m>0)&(d<D);M[u]=W[u];D[u]=d[u]
cv2.imwrite(S+'sil_mos.png',M);cv2.imwrite(S+'sil_k2.png',K);print(M.shape)
