f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
i=s.index("  else if (scr === 'title') { _st.set(-0.2, 0.55, 0);"); j=s.index("  else { _sp.set(-14.4, 1.05, 17.2);",i)
s=s[:i]+"  else if (scr === 'title') { _sp.set(-16.5, 1.15, 19.5); _st.set(-0.35, 0.55, 0); ox = -0.17; oy = -0.03; }\n"+s[j:]
s=s.replace("  if (scr === 'title') { _sp.set(-16.5, 1.15, 19.5); _st.set(-0.35, 0.55, 0); ox = -0.15; oy = 0.02; }\n","")
rep("'<div class=\"tkopf\">' + t.full + '</div>","'<div class=\"tkopf\">' + t.name + '</div>")
open(f,'w',encoding='utf8',newline='').write(s)
