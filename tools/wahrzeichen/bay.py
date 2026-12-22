from wzA_ex import *
from shapely.ops import polygonize
from shapely.geometry import Point
from wzA_geo import raw
v=V['sgp']; e=[x for x in json.load(open('osm/wzA_w_sgp.json')) if x['type']=='relation']
P=[]
for r in e:
    W=[LineString(raw('sgp',m['geometry'])*v[2]) for m in r['members'] if m.get('geometry') and len(m['geometry'])>1]
    O=[l for l,m in zip(W,[m for m in r['members'] if m.get('geometry') and len(m['geometry'])>1]) if m.get('role')!='inner']; I=[l for l,m in zip(W,[m for m in r['members'] if m.get('geometry') and len(m['geometry'])>1]) if m.get('role')=='inner']
    q=unary_union(list(polygonize(unary_union(O)))) ; i=unary_union(list(polygonize(unary_union(I)))) if I else Polygon(); q=q.difference(i); print(r['tags'].get('name'),round(q.area),q.bounds); P.append(q)
X,KO,LI=teile('sgp',v); K2,_=korridor('sgp',9)
w=unary_union(P).intersection(box(-760,60,1500,1500)).difference(K2)
B=[x['p'].buffer(3) for x in X if x['d']<900 and x['A']>150 and x['i'] in (1837,45,229,1364) or 'Merlion' in x['n']]
w=w.difference(unary_union(B)).buffer(-2).buffer(2)
g=sorted(w.geoms,key=lambda a:-a.area) if w.geom_type!='Polygon' else [w]
print([ (round(a.area),[round(b) for b in a.bounds]) for a in g[:6]])
a=Polygon(g[0].exterior).simplify(1.5); print(len(a.exterior.coords),[round(h.area) for h in g[0].interiors])
from PIL import Image,ImageDraw
im=Image.open('wzA_karte_sgp.png').convert('RGB'); d=ImageDraw.Draw(im); sc=1700/1760
for q in g[:5]: d.line([((x+760)*sc,(z+620)*sc) for x,z in q.exterior.coords],fill='#00f',width=4)
im.resize((1100,1075)).save('wzA_bay.png')
json.dump([[round(x,1),round(z,1)] for x,z in a.exterior.coords[:-1]],open('wzA_bay.json','w'))
