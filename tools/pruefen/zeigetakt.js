// Zeigetakt prüfen (3.27): bash tools/pruefen/dauer.sh js <strecke> tools/pruefen/zeigetakt.js
// Spielt Bildschirmtakte künstlich ein und zählt je Takt, was auf den Schirm und was in den Zwischenspeicher gezeichnet wird; vergleicht geteiltes und direktes Bild.
const E = window.__stkEval, gl = E('renderer').getContext(), out = {};
const raf = window.requestAnimationFrame, qc = window.__qcF; let c = { s: 0, z: 0 };
const de = gl.drawElements, da = gl.drawArrays, cl = gl.clear, di = gl.drawElementsInstanced, dai = gl.drawArraysInstanced;
const n = f => function (...a) { if (gl.getParameter(gl.DRAW_FRAMEBUFFER_BINDING)) c.z++; else c.s++; return f.apply(gl, a); };
try {
  await shot('warm');
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1500));
  E('REBUILD = false; S.pace60 = true; running = true; paused = false');
  gl.drawElements = n(de); gl.drawArrays = n(da); gl.clear = n(cl); gl.drawElementsInstanced = n(di); gl.drawArraysInstanced = n(dai);
  let t = performance.now() + 1e4;
  for (const [name, hz, jit] of [['120Hz', 120, 0], ['120Hz zittert', 120, 1.2], ['60Hz', 60, 0], ['wieder 120Hz', 120, 0]]) {
    const L = [], D = []; let lv = E('last');
    for (let i = 0; i < 30; i++) { t += 1000 / hz; c = { s: 0, z: 0 }; E('frame')(t + (i % 3 - 1) * jit); const v = E('last'); if (v !== lv) D.push(+(v - lv).toFixed(2)); lv = v; L.push(c.s ? (c.z ? 'B' : 'S') : c.z ? 'z' : '.'); }
    out[name] = L.join('') + ' dt ' + Math.min(...D.slice(-6)) + ' bis ' + Math.max(...D.slice(-6));
  }
  E('fpZeig()');
  const w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = f => { f(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); const p = new Uint8Array(w * h * 4); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, p); return p; };
  const dif = (a, b) => { let m = 0, s = 0; for (let i = 0; i < a.length; i++) { const d = Math.abs(a[i] - b[i]); s += d; if (d > m) m = d; } return { max: m, mittel: +(s / a.length).toFixed(4) }; };
  const dir = () => E('composer.render(0)'), tei = () => { E('fpRechne(0)'); E('fpZeig()'); };
  // jede Kamera, trocken und bei starkem Regen: geteiltes Bild muss dem direkten gleichen
  E('FPACE.gr = bildNeu');
  for (const wx of window.__ZT_WX || ['dry', 'heavy']) { if (wx !== 'dry') { window.__wx(wx, 1); E('tick')(E('last') + 16, true); }
    for (const k of [0, 1, 2, 3]) { E('S').cam = k; for (let i = 0; i < 3; i++) E('tick')(E('last') + 16, true); px(dir); const a = px(dir), b = px(tei), d = px(dir); out[wx + ' Kamera ' + k] = [dif(a, b).max, dif(a, d).max, E('finishPass.swap0')].join(' / '); } }
  // Größenwechsel: im selben Takt direkt zeigen
  t += 100; E('frame')(t); t += 16.7; E('bildNeu++'); c = { s: 0, z: 0 }; E('frame')(t); out.groessenwechsel = c.s > 0 && c.z > 0;
  out.glFehler = gl.getError(); out.gezeigt = E('FPACE.nz');
} finally { Object.assign(gl, { drawElements: de, drawArrays: da, clear: cl, drawElementsInstanced: di, drawArraysInstanced: dai }); window.requestAnimationFrame = raf; window.__qcF = qc; E('running = false; REBUILD = true'); raf(E('frame')); }
return out;
