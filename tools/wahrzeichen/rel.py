import json,urllib.request,urllib.parse,time
H=['https://overpass-api.de/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter','https://overpass.private.coffee/api/interpreter']
for k,bb in dict(sgp='(1.2785,103.8485,1.2985,103.8690)',mc='(43.7270,7.4130,43.7475,7.4340)',baku='(40.3560,49.8250,40.3820,49.8650)').items():
    q=f'[out:json][timeout:90];(relation["natural"="water"]{bb};relation["building"]{bb};relation["building:part"]{bb};);out body geom;'
    for v in range(12):
        try:
            e=json.loads(urllib.request.urlopen(urllib.request.Request(H[v%3],data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'geo-check/1.0'}),timeout=120).read())['elements']
            for f in ('osm/wzA_%s.json','osm/wzA_w_%s.json'):
                o=[x for x in json.load(open(f%k,encoding='utf8')) if x['type']!='relation']; json.dump(o+[x for x in e if ('natural' in x['tags'])==('_w_' in f)],open(f%k,'w'))
            print(k,len(e),'members' in e[0],flush=True); break
        except Exception as x: print(k,str(x)[:60],flush=True); time.sleep(4)
