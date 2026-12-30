// Doppelt gezeichnete durchsichtige Werkstoffe (transparent + DoubleSide ohne forceSinglePass): Kosten und Bildunterschied
// Nur mit gestartetem Rennen aussagekräftig (probe.py … --race); helligkeit unter 10 heißt: leeres Bild, Messung ungültig.
const E = window.__stkEval, R = E('renderer'), gl = R.getContext(), out = {}, raf = window.requestAnimationFrame, qc = window.__qcF; await shot('warm');
const mats = new Set(), nm = new Map(); E('scene').traverse(o => { if (!o.material) return; for (const m of [].concat(o.material)) if (m.transparent && m.side === 2) { mats.add(m); if (!nm.has(m)) nm.set(m, o); } });
out.werkstoffe = mats.size; const ms = [...mats];
try {
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1200)); E('REBUILD = false; running = true; paused = false; FPACE.gr = bildNeu');
  const w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = () => { E('composer.render(0)'); gl.bindFramebuffer(gl.FRAMEBUFFER, null); const p = new Uint8Array(w * h * 4); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, p); return p; };
  const setz = v => { for (const m of ms) { m.forceSinglePass = v; if (v) m.needsUpdate = true; } };
  const L = E('L') || 4000; const inf = R.info; inf.autoReset = true; const S = window.__DP || [.03, .3, .55, .8];
  const d = (a, b) => { let n = 0, mx = 0; for (let i = 0; i < a.length; i += 4) { const q = Math.max(Math.abs(a[i] - b[i]), Math.abs(a[i + 1] - b[i + 1]), Math.abs(a[i + 2] - b[i + 2])); if (q > 8) n++; if (q > mx) mx = q; } return n + ' Punkte>8, max ' + mx; };
  const zeit = () => { const v0 = ms.reduce((a, m) => a + m.version, 0), c0 = performance.now(); inf.autoReset = false; inf.reset(); E('composer.render(0)'); const r = [Math.round(inf.render.triangles / 1000), inf.render.calls, ms.reduce((a, m) => a + m.version, 0) - v0]; inf.autoReset = true; return r; };
  // Reihenfolge doppelt, einfach, doppelt nach dem Einpendeln der Belichtung: 'grund' ist das Eigenrauschen (bewegte Teile), 'unterschied' muss in derselben Größe liegen
  for (const f of S) { window.__view(L * f, 0, 1.2, L * f + 40, 0, 1); E('tick')(E('last') + 16, true); setz(false); for (let i = 0; i < 8; i++) px(); const a = px(), z = zeit(); setz(true); px(); const b = px(), y = zeit(); setz(false); px(); const a2 = px(); let hs = 0; for (let i = 1; i < a.length; i += 4) hs += a[i]; out[f] = { helligkeit: +(hs * 4 / a.length).toFixed(1), doppelt: z.join('/'), einfach: y.join('/'), grund: d(a, a2), unterschied: d(a, b) }; }
  setz(true);
} finally { window.requestAnimationFrame = raf; window.__qcF = qc; E('running = false; REBUILD = true'); raf(E('frame')); }
return out;
