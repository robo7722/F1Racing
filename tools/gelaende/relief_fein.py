# relief_fein.py <ordner mit fein_*.json> <strecke> ... : feines Fernrelief in relief.json übernehmen (nur diese Strecken), mit Gegenprobe gegen das grobe Raster
import json,sys,os
S=sys.argv[1]; p='relief.json'; u=json.load(open(p,encoding='utf-8'))
for k in sys.argv[2:]:
    n=json.load(open(f'{S}/fein_{k}.json')); alt=u['fern'][k]; assert len(n['d'])==n['na']*len(n['r'])
    if alt['na']==96:
        d=max(abs(alt['d'][q*96+a]-n['d'][q*2*288+a*3]) for q in range(16) for a in range(96)); print(k,'Abweichung max',d,'m')
        if d>3: print(k,'NICHT übernommen'); continue
    n.pop('m_hinweis',None); u['fern'][k]={**{a:b for a,b in alt.items() if a not in('x','z','na','r','d')},**n}
json.dump(u,open(p,'w',encoding='utf-8'),separators=(',',':')); print(os.path.getsize(p))
