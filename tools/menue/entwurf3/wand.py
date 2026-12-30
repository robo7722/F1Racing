import re
p='/tmp/claude-0/s/252742676029/scratchpad/v330/index.html'
s=open('/tmp/claude-0/s/252742676029/scratchpad/v330_alt.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r("cv.width = 1024; cv.height = 320; const tx","cv.width = 2048; cv.height = 640; const tx")
r("tx.anisotropy = 4;\n    const wall","tx.anisotropy = 8;\n    const wall")
r("rim.position.set(-6, 4, -8); sc.add(rim);","rim.position.set(-6, 4, -8); sc.add(rim); SHOW.rim = rim;")
# Legenden: gleicher Entwurf, doppelt so scharf
r("function wallDrawLegend(now, W, H) { const g = W.cv.getContext('2d'), w = W.cv.width, h = W.cv.height,","function wallDrawLegend(now, W, H) { const g = W.cv.getContext('2d'), w = W.cv.width / 2, h = W.cv.height / 2,")
i=s.index("function wallDrawLegend(now"); j=s.index("\n",i)
r("g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.textBaseline = 'alphabetic'; g.textAlign = 'left';\n","g.setTransform(2, 0, 0, 2, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.textBaseline = 'alphabetic'; g.textAlign = 'left';\n")
# Teamwand
i=s.index("function wallDraw(now)"); j=s.index("// Auswahl-Studio:",i); b=s[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a[:70]); b=b.replace(a,c)
q("w = W.cv.width, h = W.cv.height,","w = W.cv.width / 2, h = W.cv.height / 2,")
q("g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; { const gr","g.setTransform(2, 0, 0, 2, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; { const gr")
q("g.fillStyle = gr; g.fillRect(0, 0, w, h); }\n","g.fillStyle = gr; g.fillRect(0, 0, w, h); }\n  const R = wallRaster(W); { const gr = g.createRadialGradient(w * .6, h * 1.05, 10, w * .6, h * 1.05, w * .34); gr.addColorStop(0, W.c1); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.globalAlpha = .28 + .05 * Math.sin(now * .9); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.globalAlpha = .5; g.drawImage(R.linien, 0, 0, w, h); g.globalAlpha = 1; }\n  if (MENU.scr === 'driver' && SHOW.cars.length > 1) { const n = Math.max(0, SHOW.cars.findIndex(m => m.code === S.driver)); W.sel = lerp(W.sel ?? n, n, .22); W.selX = 465 + (W.sel * 2 - 1) * 58; }   /* Lichthof in der Teamfarbe und feine Schraffur */\n",1)
q("g.closePath(); g.fill(); }","""g.closePath(); g.fill();
    { const al = v(5), X = x0 + sk * (1 - (y0 + y1) / 2 / h), gl = g.createLinearGradient(X, 0, X + (x1 - x0), 0); gl.addColorStop(0, 'rgba(255,255,255,.10)'); gl.addColorStop(.35, 'rgba(255,255,255,.02)'); gl.addColorStop(.7, 'rgba(0,0,0,.12)'); gl.addColorStop(1, 'rgba(0,0,0,.28)');
      g.save(); g.clip(); g.fillStyle = gl; g.fillRect(0, 0, w, h); g.globalAlpha = al * .9; g.drawImage(R.carbon, -((now * 9) % 24), 0, w + 24, h);
      const lx = ((now * .16 + k * .27) % 1.6 - .3) * w, gs = g.createLinearGradient(lx, 0, lx + 90, 40); gs.addColorStop(0, 'rgba(255,255,255,0)'); gs.addColorStop(.5, 'rgba(255,255,255,.13)'); gs.addColorStop(1, 'rgba(255,255,255,0)'); g.globalAlpha = al; g.fillStyle = gs; g.fillRect(0, 0, w, h); g.restore();
      g.globalAlpha = Math.min(1, al + .2); g.lineWidth = 1.4; g.strokeStyle = 'rgba(255,255,255,.75)'; g.beginPath(); g.moveTo(x0 + sk * (1 - y0 / h), y0); g.lineTo(x0 + sk * (1 - y1 / h), y1); g.stroke(); } }   /* Farbfläche mit Verlauf, Struktur, wanderndem Glanz und heller Kante */""")
q("draw(0, 'rgba(255,255,255,.85)', 'rgba(255,255,255,.16)');","""for (const [lw, a] of [[13, .10], [9, .16], [5.5, .3]]) { g.lineWidth = lw; g.globalAlpha = a; draw(0, '#05070b', null); } g.globalCompositeOperation = 'lighter'; for (const [lw, a] of [[8, .07], [4.5, .16]]) { g.lineWidth = lw; g.globalAlpha = a; draw(0, W.c1, null); g.globalAlpha = a * .6; draw(0, '#ffffff', null); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';   /* Lichthof um den Namen */
    g.lineWidth = 1.8; draw(0, 'rgba(255,255,255,1)', 'rgba(255,255,255,.40)');""")
q("g.drawImage(W.cv, 0, y, w, hh, dx, y, w, hh); }","g.drawImage(W.cv, 0, y * 2, w * 2, hh * 2, dx, y, w, hh); }")
q("  W.tx.needsUpdate = true; }","  if (W.selX && MENU.scr === 'driver' && SHOW.cars.length > 1) { g.globalCompositeOperation = 'lighter'; const gr = g.createRadialGradient(W.selX, h * .97, 4, W.selX, h * .97, 92); gr.addColorStop(0, 'rgba(255,255,255,.55)'); gr.addColorStop(.35, 'rgba(255,255,255,.2)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(W.selX - 95, h * .6, 190, h * .4); g.globalCompositeOperation = 'source-over'; }   /* Fahrerwahl: Licht hinter dem gewählten Auto, wandert beim Wechsel mit */\n  g.drawImage(R.module, 0, 0, w, h); { const gr = g.createLinearGradient(0, h - 9, 0, h); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(.75, 'rgba(255,255,255,.12)'); gr.addColorStop(1, 'rgba(255,255,255,.5)'); g.fillStyle = gr; g.fillRect(0, h - 9, w, 9); }   /* Modulfugen und Lichtleiste am Fuß der Wand */\n  W.tx.needsUpdate = true; }")
ras="""// Feste Zeichnungen der LED-Wand (einmal gerechnet): feine Schraffur, Struktur der Farbflächen, Fugen der 1-m-Module mit leicht verschiedener Helligkeit
function wallRaster(W) { if (W.ras) return W.ras; const M = f => { const c = document.createElement('canvas'); c.width = 2048; c.height = 640; f(c.getContext('2d'), 2048, 640); return c; };
  return W.ras = {
    linien: M((g, w, h) => { g.strokeStyle = 'rgba(190,205,225,.16)'; g.lineWidth = 1.5; for (let x = -h; x < w; x += 22) { g.beginPath(); g.moveTo(x + h * .42, 0); g.lineTo(x, h); g.stroke(); } }),
    carbon: M((g, w, h) => { for (let y = 0; y < h; y += 12) for (let x = 0; x < w; x += 24) { const o = (y / 12) % 2 ? 12 : 0; g.fillStyle = 'rgba(0,0,0,.20)'; g.beginPath(); g.moveTo(x + o, y); g.lineTo(x + o + 10, y); g.lineTo(x + o + 5, y + 10); g.lineTo(x + o - 5, y + 10); g.fill(); } }),
    module: M((g, w, h) => { const p = w / 44; let z = 7; for (let x = 0; x < w; x += p) for (let y = h; y > 0; y -= p) { z = (z * 16807) % 2147483647; const v = z / 2147483647; g.fillStyle = v > .5 ? `rgba(255,255,255,${(v - .5) * .07})` : `rgba(0,0,0,${(.5 - v) * .16})`; g.fillRect(x, y - p, p, p); g.fillStyle = 'rgba(0,0,0,.38)'; g.fillRect(x, y - p, 1.4, p); g.fillRect(x, y - p, p, 1.4); } }) }; }
"""
s=s[:i]+ras+b+s[j:]
# Lichtschein in der Teamfarbe
r("W.name = nm; W.c1 = c1; W.c2 = c2; W.key","if (SHOW.rim) SHOW.rim.color.setHex(0x9fd8ff).lerp(new THREE.Color(c1), .55); W.name = nm; W.c1 = c1; W.c2 = c2; W.key")
r("rgba(0,0,0,.78)'; g.fillRect(0, 0, w, w); g.globalCompositeOperation = 'destination-out'","rgba(0,0,0,.66)'; g.fillRect(0, 0, w, w); g.globalCompositeOperation = 'destination-out'")
r("  _sp.x += Math.sin(t * 0.27) * 0.5;","  if (window.__p47 && scr === 'title') { _sp.set(-16.5, 1.15, 19.5); _st.set(-0.35, 0.55, 0); ox = -0.15; oy = 0.02; }\n  if (window.__p47 && scr === 'race') { _sp.set(-19, 1.2, 14.5); _st.set(-0.35, 0.6, 0); ox = -0.17; oy = 0.02; }\n  _sp.x += Math.sin(t * 0.27) * 0.5;")
r("if ((k === 'team' || k === 'driver' || k === 'track') && MENU.team","if ((k === 'team' || k === 'driver' || k === 'track' || (window.__p47 && k === 'race')) && MENU.team")
open(p,'w',encoding='utf8').write(s)
