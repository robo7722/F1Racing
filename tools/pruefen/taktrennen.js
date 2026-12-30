// Zeigetakt im echten Rennen: python3 tools/pruefen/probe.py <strecke> --race --frei --script tools/pruefen/taktrennen.js
// 120-Hz-Takte einspielen, alle Kameras, Pause und Weiter, Grafikwechsel; das Bild darf nie schwarz sein.
const E = window.__stkEval, out = {}, raf = window.requestAnimationFrame, qc = window.__qcF; await shot('warm');
const hell = () => { const gl = E('renderer').getContext(), w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, p = new Uint8Array(w * h * 4); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, p); let s = 0, n = 0; for (let i = 0; i < p.length; i += 404) { s += p[i + 1]; n++; } return Math.round(s / n); };
let t = performance.now() + 1e4; const lauf = n => { let mn = 999, mx = 0; for (let i = 0; i < n; i++) { t += 1000 / 120; const nz = E('FPACE.nz'); E('frame')(t); if (i > 1 && (E('FPACE.nz') !== nz || (!E('composer') && !E('paused')))) { const q = hell(); mn = Math.min(mn, q); mx = Math.max(mx, q); } } return 'hell ' + mn + '-' + mx + ' zwei ' + E('FPACE.zwei') + ' gfx ' + E('S').gfx + ' comp ' + !!E('composer') + ' v ' + E('pl').v.toFixed(1); };
try {
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1500));
  E('REBUILD = false; S.pace60 = true; running = true; paused = false; SG.on = false; SG.armed = true; lightsT = 99');
  try { E('profBot = true'); } catch (e) { out.bot = String(e).slice(0, 60); }
  for (const k of [0, 1, 2, 3]) { E('S').cam = k; out['Kamera ' + k] = lauf(24); }
  E('pause()'); out.pause = lauf(12); E('resume()'); out.weiter = lauf(16);
  for (const g of window.__TR_G || ['low', 'ultra']) { const b = [...document.querySelectorAll('.seg button')].find(b => b.parentElement.dataset.key === 'gfx' && b.dataset.v === g); if (!b) { out['wechsel ' + g] = 'kein Knopf: ' + [...document.querySelectorAll('.seg button')].filter(b => b.parentElement.dataset.key === 'gfx').map(b => b.dataset.v); continue; } b.click(); await new Promise(r => setTimeout(r, 200)); for (let i = 0; i < 90 && E('REBUILD'); i++) await new Promise(r => setTimeout(r, 1000)); out['wechsel ' + g] = lauf(16) + ' einPass ' + window.__einPass; }
  out.stand = E('raceState'); out.gl = E('renderer').getContext().getError();
} finally { window.requestAnimationFrame = raf; window.__qcF = qc; raf(E('frame')); }
return out;
