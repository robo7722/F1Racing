# echte Geländehöhen (Copernicus-DEM 90 m über open-meteo) für das Umland von Baku, 160-m-Raster in Spielkoordinaten
import json,math,time,urllib.request
X0,Z0,C,NX,NZ=-3200,-2800,160,42,37; la0,lo0=40.3685,49.842; D=111194.93
P=[(X0+a*C,Z0+b*C) for b in range(NZ) for a in range(NX)]; H=[None]*len(P)
for i in range(0,len(P),100):
    q=P[i:i+100]; u='https://api.open-meteo.com/v1/elevation?latitude='+','.join('%.5f'%(la0-z/D) for x,z in q)+'&longitude='+','.join('%.5f'%(lo0+x/(D*math.cos(math.radians(la0)))) for x,z in q)
    for v in range(12):
        try: H[i:i+100]=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'geo-check/1.0'}),timeout=40).read())['elevation']; break
        except Exception as e: print(i,str(e)[:60],flush=True); time.sleep(20)
    time.sleep(5)
print(H.count(None),min(h for h in H if h is not None),max(h for h in H if h is not None)); json.dump(H,open('wzA_dem.json','w'))
