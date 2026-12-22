import json,urllib.request,time,sys,xml.etree.ElementTree as ET
sys.path.insert(0,'C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad'); import vegas_karte as g
N={};W={};Re={}
def tile(bb,t=0):
    try: r=ET.fromstring(urllib.request.urlopen(urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox=%.5f,%.5f,%.5f,%.5f'%bb,headers={'User-Agent':'geo-check/1.0'}),timeout=60).read())
    except urllib.error.HTTPError as e:
        if e.code==400 and t<4:
            a,b,c,d=bb;m=(a+c)/2;n=(b+d)/2
            for q in ((a,b,m,n),(m,b,c,n),(a,n,m,d),(m,n,c,d)): tile(q,t+1);time.sleep(.5)
        else: print('F',e.code)
        return
    for n in r.iter('node'): N[n.get('id')]=(float(n.get('lat')),float(n.get('lon')))
    for w in r.iter('way'): W[w.get('id')]=({x.get('k'):x.get('v') for x in w.iter('tag')},[i.get('ref') for i in w.iter('nd')])
    for w in r.iter('relation'): Re[w.get('id')]=({x.get('k'):x.get('v') for x in w.iter('tag')},[(i.get('ref'),i.get('role')) for i in w.iter('member') if i.get('type')=='way'])
q=g.geo([[-1200,1700],[600,-1550]]); tile((q[0][0],q[0][1],q[1][0],q[1][1]))
o=[]
for i,(t,n) in W.items():
    if any(k in t for k in('building','building:part','natural','leisure','amenity','landuse','bridge','highway','man_made')): o.append(dict(id=i,t=t,p=[[round(float(v),1) for v in p] for p in g.zu([dict(lat=N[k][0],lon=N[k][1]) for k in n if k in N])]))
for i,(t,ms) in Re.items():
    if 'building' in t or 'building:part' in t: o.append(dict(id='r'+i,t=t,m=ms))
json.dump(dict(o=o),open(g.S+'wzE_osm.json','w'));print(len(o))
