exec(open('wzD_hol.py').read().split("a=frag")[0])
W=json.load(open('wzD_osm/wald.json'))['elements']; ids=[e['id'] for e in W if e['type']=='relation' and 'members' not in e]; n={}
for i in range(0,len(ids),4):
    for v in range(3):
        e=frag('[out:json][timeout:80];relation(id:%s);out geom(50.30,6.86,50.42,7.07);'%','.join(map(str,ids[i:i+4])))
        if e: n.update({x['id']:x for x in e}); break
    print(i,len(n),flush=True); time.sleep(1.5)
json.dump({'elements':[n.get(e['id'],e) if e['type']=='relation' else e for e in W]},open('wzD_osm/wald.json','w')); print('fertig',len(n),len(ids))
