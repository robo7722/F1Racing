import cv2,numpy as np,sys
S='/tmp/sil/'
B=cv2.imread(S+'sil_karte25.png');A=cv2.imread(S+'sil_karte.png');FA=B.shape[0]/A.shape[0]*0+A.shape[1]/(B.shape[1]/4)
def kachel(x,y,w,h,f,alt=0,g=20):
    I=A if alt else B;k=FA if alt else 4
    C=I[int(y*k):int((y+h)*k),int(x*k):int((x+w)*k)];C=cv2.resize(C,(int(w*f),int(h*f)),interpolation=cv2.INTER_AREA if f<k else cv2.INTER_CUBIC)
    C=cv2.convertScaleAbs(C,alpha=1.1,beta=15)
    for u in range((x//g+1)*g,x+w,g):cv2.line(C,(int((u-x)*f),0),(int((u-x)*f),C.shape[0]),(255,255,0),1);cv2.putText(C,str(u),(int((u-x)*f)+2,12),0,.42,(0,255,255),1)
    for v in range((y//g+1)*g,y+h,g):cv2.line(C,(0,int((v-y)*f)),(C.shape[1],int((v-y)*f)),(255,255,0),1);cv2.putText(C,str(v),(2,int((v-y)*f)-2),0,.42,(0,255,255),1)
    return C
if __name__=='__main__':
    z=sys.argv[1];a=list(map(float,sys.argv[2:]));print(FA);cv2.imwrite(S+z,kachel(*map(int,a[:4]),a[4],int(a[5]) if len(a)>5 else 0))
