import json,numpy as np
S='/tmp/sil/';F=4;Z=np.load(S+'sil_seg.npz');reg=Z['reg'];bahn=Z['bahn'];x0,z0,w,h=json.load(open(S+'sil_karte.json'))
A=np.array([a[:5] for a in json.loads(open(S+'sil_neu.txt').read()[6:-4])]);out={}
for q in(-1,1):
    r=[]
    for k in range(0,len(A)):
        x,z,rx,rz=A[k,1:];seen=False;e=None
        for d in np.arange(3,85,.25):
            X=int((x+rx*d*q-x0)*F);Y=int((z+rz*d*q-z0)*F)
            if not(0<=X<w and 0<=Y<h): e=(d,'R');break
            if bahn[Y,X]:
                if seen: e=(d,'S');break
            else: seen=True
            if not reg[Y,X] and not bahn[Y,X]: e=(d,'');break
        r.append(e or (85,'o'))
    out[q]=r;print('L' if q<0 else 'R');print(' '.join(f"{int(A[k,0])}:{r[k][0]:.0f}{r[k][1]}" for k in range(0,len(A),2)))
json.dump({str(k):[(float(a),b) for a,b in v] for k,v in out.items()},open(S+'sil_w.json','w'))
