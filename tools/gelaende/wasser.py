# wasser.py strecke : Teiche, Seen und Sandflächen rund um die Strecke aus OpenStreetMap (ODbL) in Spielkoordinaten -> wasser_<k>.json
import sys,os,json,math,urllib.request,urllib.parse,numpy as np
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; os.chdir(S); sys.path.insert(0,S); k=sys.argv[1]; sys.argv=['x','mapzen','0']
import reg as m
D,G,St,q=m.reg(k); e=json.load(open(k+'.json'))['elements']; la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); C=[]
for Q,t in St:
    for x in e:
        if len(x['geometry'])==len(Q) and x['tags']==t: C.append((np.array(Q)-np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']])@M0).mean(0))
T0=np.array(C); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); t0=np.median(T0[np.hypot(*(T0-T0[w]).T)<40],0); G=np.array(G); lo,hi=G.min(0)-500,G.max(0)+500
ll=lambda x,z:((z-t0[1])/M0[1,1]+la0,(x-t0[0])/M0[0,0]+lo0); a,b=ll(lo[0],hi[1]),ll(hi[0],lo[1]); B=f'({a[0]:.5f},{a[1]:.5f},{b[0]:.5f},{b[1]:.5f})'
Q=f'[out:json][timeout:40];(way["natural"~"^(water|sand|scrub|wood)$"]{B};relation["natural"="water"]{B};way["landuse"="forest"]{B};);out geom;'; d=None
for h in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://overpass-api.de/api/interpreter'):
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(h,data=urllib.parse.urlencode({'data':Q}).encode(),headers={'User-Agent':'geo-check/1.0'}),timeout=40)); break
    except Exception as x: print(h,x)
o={}
for x in d['elements']:
    t=x['tags'].get('natural') or 'wood'
    for g in ([x['geometry']] if 'geometry' in x else [r['geometry'] for r in x.get('members',[]) if r.get('role')=='outer' and 'geometry' in r]): o.setdefault(t,[]).append([[round(float((p['lon']-lo0)*M0[0,0]+t0[0])),round(float((p['lat']-la0)*M0[1,1]+t0[1]))] for p in g])
json.dump(o,open(f'wasser_{k}.json','w')); print({t:(len(v),sum(map(len,v))) for t,v in o.items()})
A=lambda P:abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
for P in sorted(o.get('water',[]),key=A,reverse=True)[:14]: print(round(A(P)),len(P),P[:3])
