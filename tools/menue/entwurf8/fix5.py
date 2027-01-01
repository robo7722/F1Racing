f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep("const d = ALL.find(c => !!TEAMS[c.team].hist === leg && (!leg || HIST_CAR[c.team]) && !TEAMS[c.team].playerOnly);","const d = leg ? ALL.find(c => HIST_CAR[c.team] && TEAMS[c.team].hist) : ALL.find(c => !TEAMS[c.team].hist && !TEAMS[c.team].playerOnly);")
rep("brightness(1.3)'","brightness(1.1)'")
open(f,'w',encoding='utf8',newline='').write(s)
