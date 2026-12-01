"""OSM-Daten zum Streckenrand holen: Rennstrecke (highway=raceway), Absperrungen (barrier=*), Kiesbetten (natural=sand …) und Asphaltflächen.
    python tools/auslauf/osm_holen.py [schlüssel …]      -> tools/auslauf/osm/<schlüssel>.json
Server: maps.mail.ru (overpass-api.de ist aus der Cloud-Umgebung nicht erreichbar)."""
import json, os, sys, time, urllib.parse, urllib.request
HIER = os.path.dirname(os.path.abspath(__file__))
# ungefähre Mitte der echten Strecke (Breite, Länge) und halbe Ausdehnung des Suchfelds in Grad (Breite)
ORTE = {
    'mel': (-37.8497, 144.9680, .022), 'monza': (45.6190, 9.2850, .025), 'yas': (24.4700, 54.6020, .02), 'spa': (50.4370, 5.9690, .028),
    'vegas': (36.1150, -115.1650, .025), 'sgp': (1.2914, 103.8610, .016), 'rbr': (47.2210, 14.7640, .014), 'sil': (52.0760, -1.0160, .02),
    'mtl': (45.5030, -73.5260, .022), 'chn': (31.3390, 121.2200, .016), 'suz': (34.8450, 136.5390, .016), 'bhr': (26.0325, 50.5110, .016),
    'jed': (21.6300, 39.1050, .03), 'mia': (25.9580, -80.2390, .014), 'bcn': (41.5700, 2.2600, .015), 'hun': (47.5810, 19.2500, .014),
    'zan': (52.3880, 4.5440, .014), 'mad': (40.4650, -3.6150, .025), 'baku': (40.3700, 49.8450, .02), 'cota': (30.1340, -97.6400, .018),
    'mex': (19.4040, -99.0890, .02), 'bra': (-23.7020, -46.6980, .014), 'qat': (25.4900, 51.4530, .016), 'mc': (43.7370, 7.4260, .012),
}
URL = 'https://maps.mail.ru/osm/tools/overpass/api/interpreter'

def holen(k):
    la, lo, d = ORTE[k]
    import math
    dl = d / math.cos(math.radians(la))
    bb = f'{la - d},{lo - dl},{la + d},{lo + dl}'
    q = f'''[out:json][timeout:180];
(way["highway"="raceway"]({bb});
 way["barrier"]({bb});
 way["natural"~"^(sand|shingle|scree|gravel|bare_rock)$"]({bb});
 way["landuse"~"^(grass|gravel)$"]({bb});
 way["surface"~"^(gravel|fine_gravel|sand|pebblestone)$"]["highway"!~"."]({bb});
 way["area:highway"]({bb});
 way["area"="yes"]["surface"~"^(asphalt|paved|concrete)$"]({bb});
 way["highway"~"^(service|pedestrian|footway|track|unclassified|residential|tertiary|secondary|primary)$"]["area"="yes"]({bb});
);
out geom;'''
    for v in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(URL, data=urllib.parse.urlencode({'data': q}).encode()), timeout=240).read()
            d = json.loads(r)
            if d.get('elements') is not None:
                return d
        except Exception as e:
            print(k, 'Fehler', e); time.sleep(5 + 10 * v)
    raise SystemExit(k + ': keine Daten')

if __name__ == '__main__':
    os.makedirs(os.path.join(HIER, 'osm'), exist_ok=True)
    for k in sys.argv[1:] or ORTE:
        f = os.path.join(HIER, 'osm', k + '.json')
        if os.path.exists(f) and '--neu' not in sys.argv:
            continue
        d = holen(k)
        el = [{'id': e['id'], 't': e.get('tags', {}), 'g': [[round(p['lat'], 7), round(p['lon'], 7)] for p in e.get('geometry', [])]} for e in d['elements'] if e.get('geometry')]
        json.dump({'ort': ORTE[k], 'el': el}, open(f, 'w'))
        print(k, len(el), 'Wege'); time.sleep(2)
