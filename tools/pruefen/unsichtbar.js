// Welche Teile des eigenen Autos tragen in Cockpit und TV-Kamera nichts zum Bild bei? Jedes Netz ausblenden, Bildpunkte zählen (Blick geradeaus und zu beiden Seiten).
const E = window.__stkEval, R = E('renderer'), gl = R.getContext(), out = {}, raf = window.requestAnimationFrame, qc = window.__qcF; await shot('warm');
try {
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1200)); E('REBUILD = false; running = true; paused = false; FPACE.gr = bildNeu');
  const w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = () => { E('composer.render(0)'); gl.bindFramebuffer(gl.FRAMEBUFFER, null); const p = new Uint8Array(w * h * 4); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, p); return p; };
  const d = (a, b) => { let n = 0; for (let i = 0; i < a.length; i++) if (Math.abs(a[i] - b[i]) > 6) { n++; i |= 3; } return n; };
  for (const k of [2, 3]) { E('S').cam = k; const M = new Map(); for (const rx of k === 2 ? [0, 1, -1] : [0]) {
    for (let i = 0; i < 25; i++) { E('GP').rx = rx; E('updateCamera')(.05); } for (let i = 0; i < 5; i++) px(); const a = px();
    const L = []; E('pl').mesh.g.traverseVisible(o => { if (o.isMesh && o.layers.mask & 1) L.push(o); });
    for (const o of L) { const t = Math.round((o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count) / 3); if (t < 1500) continue; const l = o.layers.mask, e = M.get(o) || { t, id: o.geometry.id, n: [] }; M.set(o, e); o.visible = false; px(); e.n.push(d(a, px())); o.visible = true; }
    E('GP').rx = 0; }
    out['Kamera ' + k] = [...M.values()].map(e => 'id' + e.id + ' ' + e.t + ' Dreiecke: ' + e.n.join('/')); }
} finally { window.requestAnimationFrame = raf; window.__qcF = qc; raf(E('frame')); }
return out;
