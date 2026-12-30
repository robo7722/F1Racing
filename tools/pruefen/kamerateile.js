// Welche Objekte kosten in TV- und Cockpitansicht am meisten Dreiecke? Gruppiert nach Durchgang und Herkunft (eigenes Auto, Gegner, Strecke).
const E = window.__stkEval, R = E('renderer'), out = {}, rb = R.renderBufferDirect, raf = window.requestAnimationFrame, qc = window.__qcF; let rec = null;
await shot('warm');
try {
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1200)); E('REBUILD = false; running = true; paused = false');
  const pl = E('pl'), wo = o => { let p = o; const n = []; while (p) { if (p.name) n.push(p.name); if (pl.mesh && p === pl.mesh.g) return ['ich', n[0] || '']; if (p === E('trackGroup')) return ['Strecke', n[0] || '']; if (E('cars').some(c => c.mesh && c.mesh.g === p)) return ['Gegner', '']; p = p.parent; } return ['sonst', n[0] || '']; };
  const M = new Map();
  R.renderBufferDirect = function (cam, sc, g, m, o, gr) { if (rec) { const n0 = R.info.render.triangles, a = rb.call(R, cam, sc, g, m, o, gr), d = R.info.render.triangles - n0; if (d > 0) { if (!M.has(o)) M.set(o, wo(o)); const w = M.get(o), sh = m.type === 'MeshDepthMaterial' ? 'Schatten' : 'Bild', k = sh + '|' + w[0], q = rec[k] ||= { c: 0, t: 0, L: {} }; q.c++; q.t += d; const s = (w[1] || o.name || '') + ':' + (m.name || m.type.replace('Mesh', '').slice(0, 9)) + '#' + g.id; q.L[s] = (q.L[s] || 0) + d; } return a; } return rb.call(R, cam, sc, g, m, o, gr); };
  for (const k of [0, 1, 2]) { E('S').cam = k; for (let i = 0; i < 25; i++) E('tick')(E('last') + 16, true); rec = {}; E('tick')(E('last') + 16, true); const L = rec; rec = null;
    out['Kamera ' + k] = Object.entries(L).map(([n, q]) => n + ' ' + q.c + ' Aufr. ' + Math.round(q.t / 1000) + 'k: ' + Object.entries(q.L).sort((a, b) => b[1] - a[1]).slice(0, 7).map(x => x[0] + ' ' + Math.round(x[1] / 1000)).join(', ')); }
} finally { R.renderBufferDirect = rb; window.requestAnimationFrame = raf; window.__qcF = qc; E('running = false; REBUILD = true'); raf(E('frame')); }
return out;
