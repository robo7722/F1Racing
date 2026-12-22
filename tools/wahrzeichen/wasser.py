import json,urllib.request,urllib.parse,time
H=['https://overpass-api.de/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter']
for k,bb in dict(sgp='(1.2785,103.8485,1.2985,103.8690)',mc='(43.7270,7.4130,43.7475,7.4340)',baku='(40.3560,49.8250,40.3820,49.8650)').items():
    q=f'[out:json][timeout:90];(relation["natural"="water"]{bb};way["natural"="coastline"]{bb};way["waterway"="riverbank"]{bb};way["highway"~"primary|secondary|tertiary|residential|trunk|pedestrian|unclassified"]{bb};);out tags geom;'
    for v in range(8):
        try:
            e=json.loads(urllib.request.urlopen(urllib.request.Request(H[v%2],data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'geo-check/1.0'}),timeout=120).read())['elements']; json.dump(e,open(f'osm/wzA_w_{k}.json','w')); print(k,len(e),[x['tags'].get('name') for x in e if x['type']=='relation' or 'natural' in x['tags']][:12],flush=True); break
        except Exception as x: print(k,str(x)[:60],flush=True); time.sleep(4)
