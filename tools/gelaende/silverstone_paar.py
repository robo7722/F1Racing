import cv2,sys,numpy as np
S='/tmp/sil/';M=cv2.imread(S+'sil_mos.png');K=cv2.imread(S+'sil_k2.png')
n,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:6]);f=float(sys.argv[6]) if len(sys.argv)>6 else 1
o=[]
for B in(M,K):
    I=cv2.resize(B[y*2:(y+h)*2,x*2:(x+w)*2],None,fx=f/2,fy=f/2,interpolation=3)
    for g in range(0,w,50):cv2.putText(I,str(x+g),(int(g*f),10),0,.38,(0,255,255),1)
    for g in range(0,h,50):cv2.putText(I,str(y+g),(0,int(g*f)+4),0,.38,(0,255,255),1)
    o+=[I,np.full((I.shape[0],6,3),255,np.uint8)]
cv2.imwrite(S+n,np.hstack(o[:3]))
