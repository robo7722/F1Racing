import re
f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep("ox = scr === 'race' ? -0.27 : -0.2;","ox = scr === 'race' ? -0.21 : -0.2;")
rep("if (W.team && HIST_CAR[W.team] && TEAMS[W.team]) return wallDrawLegend","if (W.team && HIST_CAR[W.team] && TEAMS[W.team] && !['title', 'track', 'race'].includes(MENU.scr)) return wallDrawLegend")
i=s.index('function roadSpiegel'); j=i+900; seg=s[i:j]; n=len(re.findall(r'\bTH\.night\b',seg)); seg=re.sub(r'\bTH\.night\b','(TH || {}).night',seg); s=s[:i]+seg+s[j:]; print('TH.night ersetzt',n)
open(f,'w',encoding='utf8',newline='').write(s)
