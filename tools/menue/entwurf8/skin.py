f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# LED-Wand: doppelte Auflösung, feinere Leuchtpunkte
rep("cv.width = 1024; cv.height = 320; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4;","cv.width = 2048; cv.height = 640; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;")
rep("led.repeat.set(220, 68.75)","led.repeat.set(420, 131.25)")
rep("g = W.cv.getContext('2d'), w = W.cv.width, h = W.cv.height, F = '\"Titillium Web\"","g = W.cv.getContext('2d'), w = W.cv.width / 2, h = W.cv.height / 2, F = '\"Titillium Web\"")
rep("g = W.cv.getContext('2d'), w = W.cv.width, h = W.cv.height, sk = h * 0.42,","g = W.cv.getContext('2d'), w = W.cv.width / 2, h = W.cv.height / 2, sk = h * 0.42,")
rep("g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#07090d')","g.setTransform(2, 0, 0, 2, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#07090d')")
rep("g.drawImage(W.cv, 0, y, w, hh, dx, y, w, hh); } }","g.drawImage(W.cv, 0, y * 2, w * 2, hh * 2, dx, y, w, hh); } }")
rep("function wallDrawLegend(now, W, H) { const g = W.cv.getContext('2d'), w = W.cv.width / 2, h = W.cv.height / 2,","function wallDrawLegend(now, W, H) { W.cv.getContext('2d').setTransform(2, 0, 0, 2, 0, 0); const g = W.cv.getContext('2d'), w = W.cv.width / 2, h = W.cv.height / 2,")
# Streckenbild als Fläche in der Wand (Lage aus der Zielkamera der Seite)
rep("  W.tx.needsUpdate = true; }\n// Auswahl-Studio","""  if (MENU.scr === 'track' || MENU.scr === 'race' || MENU.scr === 'title') wallStrecke(g, now, W); else W.sk = null;
  W.tx.needsUpdate = true; }
const WS = {}, WS_FELD = { track: [.50, .985, .16, .52], race: [.60, .98, .10, .40], title: [.47, .95, .08, .50] };
function wallStrecke(g, now, W) { const k = S.track, R = SHOW.wr; if (!R) return; let o = WS[k]; if (!o) { o = WS[k] = new Image(); o.src = `textures/menue/st_${k}.webp`; } if (!o.complete || !o.width) return;
  if (W.sk !== k) { W.sk = k; W.st0 = now; } const gl = now - W.st0 < .55, [x0, y0, x1, y1] = R, bw = x1 - x0, bh = y1 - y0, q = bw / bh, iq = o.width / o.height, sw = iq > q ? o.height * q : o.width, sh = iq > q ? o.height : o.width / q;
  g.save(); g.beginPath(); g.rect(x0, y0, bw, bh); g.clip(); g.filter = 'saturate(1.4) contrast(1.08) brightness(1.5)'; const z = 1.04 + .02 * Math.sin(now * .25), zw = bw * z, zh = bh * z;
  g.drawImage(o, (o.width - sw) / 2, (o.height - sh) / 2, sw, sh, x0 - (zw - bw) / 2, y0 - (zh - bh) / 2, zw, zh); g.filter = 'none';
  if (gl) for (let i = 0; i < 7; i++) { const t = Math.random(), d = .03 + Math.random() * .08, dx = (Math.random() - .5) * bw * .22; g.drawImage(W.cv, x0 * 2, (y0 + t * bh * (1 - d)) * 2, bw * 2, bh * d * 2, x0 + dx, y0 + t * bh * (1 - d), bw, bh * d); }
  g.restore(); g.lineWidth = 1.2; g.strokeStyle = 'rgba(255,255,255,.7)'; g.strokeRect(x0, y0, bw, bh); }
function wallZiel(scr, von, auf, ox, oy, W2, H2) { const F = WS_FELD[scr]; if (!F || !SHOW.cam) return; const c = (SHOW.wbc ||= SHOW.cam.clone()); c.position.copy(von); c.lookAt(auf); c.aspect = W2 / H2; c.setViewOffset(W2, H2, ox * W2, oy * H2, W2, H2); c.updateProjectionMatrix(); c.updateMatrixWorld(true);
  const p_ = (x, y) => { const p = c.position.clone().set(x * 2 - 1, 1 - y * 2, .5).unproject(c).sub(c.position), t = (-6.5 - c.position.z) / p.z; return [Math.min(8.2, c.position.x + p.x * t), c.position.y + p.y * t]; };
  const a = p_(F[0], F[2]), b = p_(F[1], F[3]); SHOW.wr = [(a[0] + 22) / 44 * 1024, (1 - a[1] / 13.75) * 320, (b[0] + 22) / 44 * 1024, (1 - b[1] / 13.75) * 320]; }
// Auswahl-Studio""")
rep("  if (!SHOW.cp) { SHOW.cp = _sp.clone(); SHOW.ct = _st.clone(); SHOW.ox = ox; SHOW.oy = oy; }","  wallZiel(scr, _sp, _st, ox, oy, W2, H2);\n  if (!SHOW.cp) { SHOW.cp = _sp.clone(); SHOW.ct = _st.clone(); SHOW.ox = ox; SHOW.oy = oy; }")
s=s.replace("</head>",'<link rel="stylesheet" href="skin.css">\n</head>',1) if '</head>' in s else s.replace("</style>\n",'</style>\n<link rel="stylesheet" href="skin.css">\n',1)
open(f,'w',encoding='utf8',newline='').write(s)
