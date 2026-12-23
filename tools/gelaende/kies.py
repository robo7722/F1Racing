# je Seite und Streckenpunkt: Boden 3-9 m neben der Fahrbahn aus dem Luftbild (k = Kies, a = Asphalt/Beton, g = Gras)
import json,sys,numpy as np
from PIL import Image
k=sys.argv[1]; hw=float(sys.argv[2]); I=np.asarray(Image.open(f'wzE_lb_{k}.png').convert('RGB')).astype(float); X,Z,R=json.load(open(f'wzE_lb_{k}.png.json')); S=I.shape[0]
s=open('C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/wzE/index.html',encoding='utf-8').read(); K={'hun':'"hu-1986":','monza':'"it-1922":'}[k]
P=None
i=-1
while True:
    i=s.find(K,i+1)
    if i<0: break
    j=s[i+len(K):i+len(K)+8]
    if j.startswith('{"pts"'): P=json.JSONDecoder().raw_decode(s[i+len(K):])[0]['pts']; break
if P is None:
    i=s.index("'"+K[1:-2]+"': {"); i=s.index('[',i); P=json.JSONDecoder().raw_decode(s[i:])[0]
P=np.array(P)[:,:2]; print(len(P))
d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[P,P[:1]],axis=0).T))]; L=d[-1]; print('L',L)
q=np.arange(0,L,10); PP=np.r_[P,P[:1]]; C=np.c_[np.interp(q,d,PP[:,0]),np.interp(q,d,PP[:,1])]; T=np.roll(C,-1,0)-np.roll(C,1,0); T/=np.hypot(*T.T)[:,None]; N=np.c_[-T[:,1],T[:,0]]
def px(p): 
    u=int((p[0]-X+R)/2/R*S); v=int((p[1]-Z+R)/2/R*S)
    return I[max(0,v-1):v+2,max(0,u-1):u+2].reshape(-1,3).mean(0) if 0<=u<S and 0<=v<S else np.array([0,0,0.])
for sd,n in((1,'rechts'),(-1,'links')):
    out=''
    for c,m in zip(C,N):
        t=''
        for o in (3,6,10):
            r,g,b=px(c+m*sd*(hw+o)); l=(r+g+b)/3
            t+= 'k' if l>120 and r-b>22 and r>=g else 'a' if abs(r-b)<24 and abs(g-r)<12 and l>62 else 'g'
        out+=max('kag',key=t.count) if max(t.count(x) for x in 'kag')>1 else t[1]
    print(n)
    a=0
    for i in range(1,len(out)+1):
        if i==len(out) or out[i]!=out[a]:
            if i-a>1: print(f'{a*10}-{i*10}:{out[a]}',end='  ')
            a=i
    print()
