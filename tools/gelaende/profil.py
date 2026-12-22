# profil.py <ds> <anzahl> key... : echte Höhen entlang der Strecke, Vergleich mit hd.el des Spiels -> prof_<key>.json
import sys,os,json,re,math,numpy as np,urllib.request,time; S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/osm/'; W='C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/grafik/index.html'
txt=open(W,encoding='utf-8').read(); os.chdir(S); sys.path.insert(0,S); import reg as m
def spiel(k):
    z=re.search(r"\n  %s: \{[^\n]*?hd: TRACK_HD\['([^']+)'\]"%k,txt); n=z.group(1); i=txt.find('"%s":{'%n,txt.find('TRACK_HD')); 
    if i<0: i=txt.find("'%s'"%n,txt.find('TRACK_HD')); 
    j=txt.find('\n',i); seg=txt[i:min(j if j>0 else i+400000,i+400000)]; nx=re.search(r'"[a-z]{2}-\d{4}":',seg[12:]); seg=seg[:nx.start()+12] if nx else seg; e=re.search(r'"?el"?:\s*\[([^\]]*)\]',seg); P=re.search(r'"?pts"?:\s*(\[\[.*?\]\])',seg); return np.array(json.loads(P.group(1)),float),(np.array([float(x) for x in e.group(1).split(',')]) if e else None)
def hole(ds,LL):
    H=[]
    for i in range(0,len(LL),100):
        q='|'.join('%.6f,%.6f'%p for p in LL[i:i+100]); 
        for v in range(4):
            try: r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.opentopodata.org/v1/%s?locations=%s'%(ds,q),headers={'User-Agent':'elevation-lookup/1.0'}),timeout=30)); break
            except Exception as x: time.sleep(2.5)
        H+=[x['elevation'] for x in r['results']]; time.sleep(1.1)
    return np.array(H,float)
if __name__=='__main__':
    for k in sys.argv[3:]:
        try:
            P,el=spiel(k); D,G,St,q=m.reg(k); e=json.load(open(k+'.json'))['elements']; A=[];B=[]
            la0=np.mean([p['lat'] for x in e for p in x['geometry']]); lo0=np.mean([p['lon'] for x in e for p in x['geometry']]); M0=np.array([[111320*math.cos(math.radians(la0)),0],[0,-110574]]); K=[]
            for Q,t in St:
                for x in e:
                    if len(x['geometry'])==len(Q) and x['tags']==t: X=np.array([[p['lon']-lo0,p['lat']-la0] for p in x['geometry']]); K.append((X,np.array(Q,float),(np.array(Q)-X@M0).mean(0)))
            T0=np.array([c[2] for c in K]); w=max(range(len(T0)),key=lambda i:(np.hypot(*(T0-T0[i]).T)<40).sum()); ok=[c for c in K if np.hypot(*(c[2]-T0[w]))<40]
            A=np.concatenate([np.c_[c[0],np.ones(len(c[0]))] for c in ok]); B=np.concatenate([c[1] for c in ok]); o=np.array([lo0,la0,0]); M=np.linalg.lstsq(A,B,rcond=None)[0]; I=np.linalg.inv(np.array([[*M[0],0],[*M[1],0],[*M[2],1]])); print(k,'Rest',np.abs(A@M-B).max().round(1),end=' ')
            n=int(sys.argv[2]) or len(P); ix=np.unique(np.linspace(0,len(P)-1,n).round().astype(int)); LL=[tuple((np.array([P[i][0],P[i][1],1])@I)[[1,0]]+o[[1,0]]) for i in ix]; H=hole(sys.argv[1],LL); H=H-H[0]
            json.dump({'ix':ix.tolist(),'h':H.tolist(),'n':len(P)},open(f'prof_{k}_{n}.json','w')); g=(el-el[0])[ix] if el is not None else np.zeros(len(ix)); c=np.corrcoef(g,H)[0,1] if el is not None and np.ptp(g)>0 else 0
            print(f'{k}: echt {np.ptp(H):.0f} m, Spiel {np.ptp(g):.0f} m, Übereinstimmung {c:.2f}, größte Abweichung {np.abs(g-H).max():.0f} m',flush=True)
        except Exception as x: print(k,'Fehler',repr(x)[:120],flush=True)
