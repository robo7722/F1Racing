# Parks, Rasen, Wald, Plätze aus OSM (Overpass) für sgp und baku
import json,urllib.request,urllib.parse,time
for k,bb in dict(baku='(40.3480,49.8130,40.3900,49.8750)',sgp='(1.2745,103.8450,1.3005,103.8720)').items():
    q=f'[out:json][timeout:90];(way["leisure"~"park|garden|pitch|playground"]{bb};way["landuse"~"grass|forest|recreation_ground|village_green|flowerbed"]{bb};way["natural"~"wood|scrub|grassland"]{bb};relation["leisure"~"park|garden"]{bb};way["amenity"="parking"]{bb};);out body geom;'
    for h in ['https://overpass-api.de/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter','https://overpass.private.coffee/api/interpreter']*5:
        try: e=json.loads(urllib.request.urlopen(urllib.request.Request(h,data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'geo-check/1.0'}),timeout=100).read())['elements']; json.dump(e,open(f'osm/wzA_gr_{k}.json','w')); print(k,len(e),flush=True); break
        except Exception as x: print(k,str(x)[:60],flush=True); time.sleep(5)
