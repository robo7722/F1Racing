# Straßen, Zufahrten, Wege und Grünflächen rund um die Strecke für VEGAS_BODEN (Koordinaten in Metern, ganzzahlig)
import json
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/'
o=json.load(open(S+'wzE_osm.json'))['o'];D=json.load(open(S+'osm/g_vegas.json'));PP=D['PP'];L=LineString(PP+[PP[0]])
from collections import Counter
print(Counter(e['t'].get('highway') for e in o if 'highway' in e['t']).most_common(20)); print(Counter((k,e['t'][k]) for e in o for k in('natural','leisure','landuse') if k in e['t']).most_common(25))
B={'motorway':0,'primary':22,'secondary':20,'tertiary':14,'residential':10,'unclassified':11,'service':6,'motorway_link':8,'primary_link':8,'secondary_link':8,'footway':3,'path':3,'pedestrian':6}
W={}; n=0
for e in o:
    t=e['t'];h=t.get('highway')
    if h not in B or not B[h] or 'p' not in e or len(e['p'])<2 or t.get('tunnel') or t.get('bridge') or t.get('indoor') or t.get('footway')=='crossing' or t.get('service')=='parking_aisle' or t.get('layer','0')[0]=='-': continue
    g=LineString(e['p']);d=g.distance(L)
    if h in('footway','path','pedestrian'):
        if d>90 or g.length<22: continue
    elif d>330 or g.length<16: continue
    b=B[h]; b=min(26,float(t['lanes'])*3.4+1) if t.get('lanes','').isdigit() and h!='service' else b
    g=g.simplify(1.6); q=[]
    for x,z in g.coords: q+=[round(x),round(z)]
    W.setdefault(int(round(b)),[]).append(q);n+=len(q)//2
G=[]
for e in o:
    t=e['t']
    if 'p' not in e or len(e['p'])<4: continue
    if t.get('landuse') in('grass','flowerbed','greenfield','recreation_ground') or t.get('leisure') in('garden','park','golf_course') or t.get('natural') in('wood','scrub','grassland','shrubbery'):
        g=Polygon(e['p']).buffer(0)
        if g.area<60 or g.distance(L)>330 or g.area>60000: continue
        g=g.simplify(1.8); g=g if g.geom_type=='Polygon' else max(g.geoms,key=lambda a:a.area); G.append([v for p in list(g.exterior.coords)[:-1] for v in (round(p[0]),round(p[1]))])
s=json.dumps({'w':W,'g':G},separators=(',',':'));print({k:len(v) for k,v in W.items()},n,len(G),len(s));open(S+'wzE_boden.json','w').write(s)
# Zusatz: Seeufer, Gärten vor Mirage, Treasure Island, Caesars, Wynn und Bellagio-Süd als Grün; s = Wasserflächen (bleiben frei)
d=json.load(open(S+'wzE_boden.json')); ring=lambda g:[round(v,1) for p in list(g.exterior.coords)[:-1] for v in p]; P={e['id']:e['p'] for e in o if 'p' in e}
d['g'].append([round(v) for v in ring(Polygon(P['22971030']).buffer(17).simplify(2))])
d['g']+=[[-705,-610,-645,-592,-622,-520,-634,-440,-700,-440],[-472,-905,-440,-885,-460,-832,-484,-850],[-735,-160,-672,-160,-672,20,-735,20],[-135,-1020,-22,-1020,-8,-890,-62,-885],[-850,585,-700,600,-700,640,-850,640]]
d['s']=[ring(Polygon(P[i]).simplify(1)) for i in ('22971030','115776193','111367850','543638178','111367860')]
json.dump(d,open(S+'wzE_boden.json','w'),separators=(',',':'))
