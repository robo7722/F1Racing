exec(open('/tmp/sil/sil_kerb.py').read().split("G=cv2")[0])
for r in range(4):
    rows=[]
    for c in range(3):
        a=(r*3+c)*500;mm=np.arange(a,a+500,1/3.);o=np.arange(-15,15,1/8.)
        I=lambda T:np.interp(mm,m,T)
        x,z,rx,rz=I(X),I(Z),I(RX),I(RZ)
        u=((x[None]+rx[None]*o[:,None]-x0)*F).astype(np.float32);v=((z[None]+rz[None]*o[:,None]-z0)*F).astype(np.float32)
        R=cv2.remap(B,u,v,cv2.INTER_CUBIC)
        for g in range(0,500,20): cv2.line(R,(g*3,0),(g*3,8 if g%100 else 20),(0,255,255),1); cv2.putText(R,str(a+g),(g*3+2,12),0,.38,(0,255,255),1)
        rows.append(R)
    cv2.imwrite(f'st{r}.jpg',np.vstack(rows))
