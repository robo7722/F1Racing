import json,urllib.request,urllib.parse,time
H=['https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter']
def frag(q):
    for v in range(9):
        h=H[v%3]
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(h,data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'geo-check/1.0'}),timeout=90).read())['elements']
        except Exception as ex: print(h[8:26],str(ex)[:60],flush=True); time.sleep(5)
a=frag('[out:json][timeout:60];way["highway"="raceway"](50.32,6.90,50.40,7.03);out tags geom;'); json.dump({'elements':a},open('wzD_osm/strecke.json','w')); print(len(a)); time.sleep(2)
for n,b in (('burg','50.3375,6.938,50.354,6.966'),('acht','50.381,7.004,50.390,7.018')):
    e=frag(f'[out:json][timeout:60];(way["building"]({b});relation["building"]({b});way["historic"]({b});relation["historic"]({b});way["barrier"]({b});way["man_made"]({b});way["landuse"]({b});way["natural"]({b});relation["landuse"]({b});relation["natural"]({b});way["highway"]({b});node["historic"]({b});node["natural"]({b});node["man_made"]({b}););out tags geom;'); json.dump({'elements':e},open(f'wzD_osm/{n}.json','w')); print(n,len(e)); time.sleep(2)
