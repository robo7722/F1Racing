import json,re,math,numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import least_squares
s=open(r'C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/wzA/index.html',encoding='utf8').read()
i=s.index('const TRACK_HD = ')+len('const TRACK_HD = ');HD,_=json.JSONDecoder().raw_decode(s[i:])
K=dict(sgp=('sg-2023',103.85795653043478,1.2906749130434783,.99947),mc=('mc-1929',7.4206,43.7347,1),baku=('az-2026',49.842,40.3685,1))
D=111194.93
def track(k):
    if k!='sgp': return np.array([q[:2] for q in json.loads(''.join(json.load(open(f'wzA_px_{k}.json')).split('\n')))['p']])
    return np.array([p[:2] for p in HD[K[k][0]]['pts']])
def osm(k): return json.load(open(f'osm/wzA_{k}.json',encoding='utf8'))
def raw(k,g): _,lo,la,_s=K[k]; return np.array([[(p['lon']-lo)*D*math.cos(math.radians(la)),-(p['lat']-la)*D] for p in g])
def fit(k):
    R=[]
    for e in osm(k):
        if e.get('tags',{}).get('highway')=='raceway' and 'pit' not in str(e['tags']).lower():
            P=raw(k,e['geometry'])
            for a,b in zip(P,P[1:]):
                n=max(1,int(np.hypot(*(b-a))/8)); R+= [a+(b-a)*t/n for t in range(n)]
    R=np.array(R); T=cKDTree(track(k)); best=None
    for x0 in ([0,0],[300,0],[-300,0],[0,300],[0,-300]):
        f=lambda v:np.minimum(T.query(np.c_[R[:,0]*v[2]-R[:,1]*v[3]+v[0],R[:,1]*v[2]+R[:,0]*v[3]+v[1]])[0],60)
        r=least_squares(f,[*x0,1,0],diff_step=1e-3)
        if best is None or r.cost<best.cost: best=r
    v=best.x;return v,np.median(f(v)),np.percentile(f(v),90),len(R)
if __name__=='__main__':
    for k in K: print(k,len(track(k)),fit(k))
