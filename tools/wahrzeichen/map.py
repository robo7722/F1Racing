import json,math,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
from wzA_geo import raw,osm,K
import wzA_geo
def px(k): return json.loads(''.join(json.load(open(f'wzA_px_{k}.json')) .split('\n')))
def ring(k,e,v):
    g=e.get('geometry') or max((m['geometry'] for m in e.get('members',[]) if m.get('role') in('outer','outline','') and m.get('geometry')),key=len,default=None)
    if not g: return None
    P=raw(k,g); return np.c_[P[:,0]*v[2]-P[:,1]*v[3]+v[0],P[:,1]*v[2]+P[:,0]*v[3]+v[1]]
if __name__=='__main__':
    k=sys.argv[1]; v=[float(x) for x in sys.argv[2].split(',')]; box=[float(x) for x in sys.argv[3].split(',')]; mode=sys.argv[4] if len(sys.argv)>4 else 'name'
    X0,Z0,X1,Z1=box; sc=1700/max(X1-X0,Z1-Z0); f=lambda p:((p[0]-X0)*sc,(p[1]-Z0)*sc)
    im=Image.new('RGB',(int((X1-X0)*sc),int((Z1-Z0)*sc)),'#fff'); d=ImageDraw.Draw(im); F=ImageFont.truetype('arial.ttf',12)
    D=px(k); T=np.array([q[:2] for q in D['p']]); L=[]
    for i,e in enumerate(osm(k)):
        t=e.get('tags',{}); r=ring(k,e,v)
        if r is None or len(r)<2: continue
        c='#9cc8f0' if t.get('natural')=='water' or t.get('leisure')=='swimming_pool' else '#cfe8c0' if t.get('leisure') else '#c8b8a8' if 'building' in t else None
        if c and len(r)>2: d.polygon([f(p) for p in r],fill=c,outline='#765')
        else: d.line([f(p) for p in r],fill='#c0f',width=2)
        q=r.mean(0); 
        if 'building' in t or t.get('historic'): L.append((q,(t.get('name','')[:26]+' ' if mode=='name' else str(i)+' ')+str(t.get('height') or t.get('building:levels','')+('L' if 'building:levels' in t else ''))))
    for i in range(len(T)): d.line([f(T[i]),f(T[(i+1)%len(T)])],fill='#d00',width=max(2,int(12*sc)))
    for i in range(0,len(T),25): d.text(f(T[i]),str(round(i*2*D['DS'])),fill='#00f',font=F)
    for s in D['stands']:
        l,dd,x,z,r,o=s; c,sn=math.cos(r),math.sin(r); d.polygon([f((x+a*c+b*sn,z-a*sn+b*c)) for a,b in((0,-l/2),(dd,-l/2),(dd,l/2),(0,l/2))],outline='#080',width=2)
    for q,t in L:
        if t.strip(): d.text(f(q),t,fill='#000',font=F,anchor='mm')
    im.save(f'wzA_karte_{k}.png'); print(im.size)
