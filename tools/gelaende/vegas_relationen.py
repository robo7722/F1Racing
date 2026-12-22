import json,urllib.request,time,xml.etree.ElementTree as ET, vegas_karte as g
R={}
for i in ('1599958','1606512','7770314','5342155','20214578','4649048','6930149','6138879'):
    r=ET.fromstring(urllib.request.urlopen(urllib.request.Request(f'https://api.openstreetmap.org/api/0.6/relation/{i}/full',headers={'User-Agent':'geo-check/1.0'}),timeout=60).read()); N={n.get('id'):dict(lat=float(n.get('lat')),lon=float(n.get('lon'))) for n in r.iter('node')}
    W={w.get('id'):[[round(float(v),1) for v in p] for p in g.zu([N[x.get('ref')] for x in w.iter('nd')])] for w in r.iter('way')}
    m=[x for x in r.iter('relation') if x.get('id')==i][0]; R['r'+i]=[[W[x.get('ref')],x.get('role')] for x in m.iter('member') if x.get('ref') in W]; time.sleep(1); print(i,[(len(a),b) for a,b in R['r'+i]],{t.get('k'):t.get('v') for t in m.iter('tag') if t.get('k') in('name','height','building:levels')})
json.dump(R,open('wzE_rel.json','w'))
