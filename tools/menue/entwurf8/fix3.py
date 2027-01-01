f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep("  _sp.x += Math.sin(t * 0.27) * 0.5; _sp.y", "  if (scr === 'race') { _sp.set(-16.5, 1.15, 19.5); _st.set(-0.35, 0.55, 0); ox = -0.24; oy = -0.03; }\n  _sp.x += Math.sin(t * 0.27) * 0.5; _sp.y")
rep("showroomWall(MENU.team, t.name); }","showroomWall(MENU.team, ' '); }")
rep("showroomWall(MENU.team, k === 'track' && TRACKS[S.track] ? TRACKS[S.track].name : null); }","showroomWall(MENU.team, k === 'track' || k === 'race' ? ' ' : null); }")
s=s.replace("race: [.62, .99, .16, .50]","race: [.55, .96, .12, .54]")
open(f,'w',encoding='utf8',newline='').write(s)
