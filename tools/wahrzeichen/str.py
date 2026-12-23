# Benjamin Sheares Bridge / East Coast Parkway: Achse aus OSM in Spielkoordinaten
import json,urllib.request,urllib.parse,time
from wzA_ex import V; from wzA_map import ring
q='[out:json][timeout:60];way["highway"~"motorway|trunk"]["bridge"](1.2785,103.8545,1.2985,103.8690);out body geom;'
for h in ['https://overpass-api.de/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter','https://overpass.private.coffee/api/interpreter']*3:
    try: e=json.loads(urllib.request.urlopen(urllib.request.Request(h,data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'geo-check/1.0'}),timeout=90).read())['elements']; break
    except Exception as x: print(str(x)[:60]); time.sleep(4)
import inspect; from wzA_geo import K,D; import math
_,lo,la,_s=K['sgp']; v=V['sgp']
o=[]
for w in e:
    P=[(round((g['lon']-lo)*D*math.cos(math.radians(la))*v[2]+v[0],1),round(-(g['lat']-la)*D*v[2]+v[1],1)) for g in w['geometry']]
    o.append((w['tags'].get('name'),w['tags'].get('lanes'),w['tags'].get('layer'),P)); print(o[-1][:3],len(P),P[0],P[-1])
json.dump(o,open('osm/wzA_str.json','w'))
