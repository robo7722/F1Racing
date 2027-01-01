f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
# Rennseite: Kamera weiter weg (Auto kleiner) und weiter nach rechts, damit es frei neben den Feldern steht
rep("ox = scr === 'race' ? -0.21 : -0.2; oy = 0.02; }","ox = scr === 'race' ? -0.25 : -0.2; oy = 0.02; if (scr === 'race') _sp.z = 27.8; }")
open(f,'w',encoding='utf8',newline='').write(s)
