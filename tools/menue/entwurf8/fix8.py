f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep("if (scr === 'race') _sp.z = 27.8; }","if (scr === 'race') { _sp.y = 2.7; _sp.z = 21; ox = -0.22; } }")
# Rennseite: das Auto dreht sich startbereit mit dem Heck zum Betrachter, beim Verlassen wieder zurück
rep("  if (SHOW.scr !== scr) { SHOW.scr = scr; showroomPick(); }","  if (SHOW.scr !== scr) { SHOW.scr = scr; showroomPick(); }\n  { const ziel = scr === 'race' ? SHOW_ROT - Math.PI / 2 + .42 : SHOW_ROT, kd = 1 - Math.exp(-dt * 3); for (const m of SHOW.cars) m.g.rotation.y += (ziel - m.g.rotation.y) * kd; }")
open(f,'w',encoding='utf8',newline='').write(s)
