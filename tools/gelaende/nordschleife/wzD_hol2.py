exec(open('wzD_hol.py').read().split("a=frag")[0])
import os
D={}
for i in range(3):
    for j in range(3):
        b='%.4f,%.4f,%.4f,%.4f'%(50.318+.028*i,6.885+.0534*j,50.318+.028*(i+1),6.885+.0534*(j+1)); e=None
        for v in range(3):
            e=frag(f'[out:json][timeout:50];(way["landuse"="forest"]({b});way["natural"~"wood|scrub"]({b});relation["landuse"="forest"]({b});relation["natural"="wood"]({b}););out tags geom;')
            if e is not None: break
        for x in e or []: D[(x['type'],x['id'])]=x
        print(i,j,None if e is None else len(e),flush=True); time.sleep(1.5)
json.dump({'elements':list(D.values())},open('wzD_osm/wald.json','w')); print('wald',len(D))
