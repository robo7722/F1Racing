import json,glob,os,sys; S=sys.argv[1]; o={'fern':{},'nah':{}}
if os.path.exists('relief.json'): o['flaechen']=json.load(open('relief.json')).get('flaechen',{})   # Teiche, Sand, Busch, Wald (wasser.py) bleiben erhalten
for a in ('fern','nah'):
    for f in glob.glob(f'{S}/{a}_*.json'): o[a][os.path.basename(f)[len(a)+1:-5]]=json.load(open(f))
json.dump(o,open('relief.json','w'),separators=(',',':')); print({k:list(v) for k,v in o.items()},os.path.getsize('relief.json'))
