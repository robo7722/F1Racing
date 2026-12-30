// Last je Bild und Kamera (0 Verfolger, 1 TV, 2 Cockpit, 3 Helm), je render()-Aufruf aufgeschlüsselt: bash tools/pruefen/dauer.sh js <strecke> tools/pruefen/kameralast.js
const E = window.__stkEval, R = E('renderer'), out = {}, orig = R.render, raf = window.requestAnimationFrame, qc = window.__qcF; let rec = null;
await shot('warm');
try {
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1200)); E('REBUILD = false; running = true; paused = false');
  R.render = function (sc, cam) { const i = R.info.render, a = R.info.autoReset; R.info.autoReset = false; const c0 = i.calls, t0 = i.triangles; orig.call(R, sc, cam); R.info.autoReset = a;
    if (rec) { const t = R.getRenderTarget(), dc = i.calls - c0, dt = i.triangles - t0; rec.push([sc.type === 'Scene' ? (sc === E('scene') ? 'Welt' : 'Szene') : 'Vollbild', cam.type.slice(0, 5) + cam.layers.mask, t ? t.width + 'x' + t.height : 'Schirm', dc, Math.round(dt / 1000)]); } };
  const gl = R.getContext(), bs = gl.bufferSubData; let by = 0; gl.bufferSubData = function (...a) { const d = a[2]; if (d && d.byteLength) by += a[4] ? a[4] * d.BYTES_PER_ELEMENT : d.byteLength; return bs.apply(gl, a); };
  try { for (const k of [0, 1, 2, 3]) { E('S').cam = k; for (let i = 0; i < 25; i++) E('tick')(E('last') + 16, true); rec = []; by = 0; E('tick')(E('last') + 16, true); const L = rec; rec = null;
    out['Kamera ' + k] = { aufrufe: L.reduce((a, x) => a + x[3], 0), tausendDreiecke: L.reduce((a, x) => a + x[4], 0), KB: Math.round(by / 1024), teile: L.filter(x => x[0] !== 'Vollbild').map(x => x.join(' ')), vollbild: L.filter(x => x[0] === 'Vollbild').map(x => x[2]).join(',') }; } }
  finally { gl.bufferSubData = bs; }
} finally { R.render = orig; window.requestAnimationFrame = raf; window.__qcF = qc; E('running = false; REBUILD = true'); raf(E('frame')); }
return out;
