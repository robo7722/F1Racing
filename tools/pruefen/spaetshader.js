// Welche Shaderprogramme und Texturen entstehen erst im laufenden Rennen (Ruckler)? probe.py <strecke> --race --frei --script tools/pruefen/spaetshader.js
const E = window.__stkEval, R = E('renderer'), gl = R.getContext(), out = { prog: [], tex: [] }, raf = window.requestAnimationFrame, qc = window.__qcF;
const P = R.info.programs, bekannt = new Set(P.map(p => p.cacheKey)); let bild = -1, cam = 0;
const fn = n => { const o = gl[n].bind(gl); return o; }, tI = fn('texImage2D'), tS = fn('texSubImage2D'), tT = fn('texStorage2D');
const masse = a => (a[a.length - 1]?.src || '').split('/').pop().slice(0, 40) + ' ' + (a[a.length - 1]?.width || '') + 'x' + (a[a.length - 1]?.height || '') + ' ' + a.filter(x => typeof x === 'number').slice(1, 7).join(',') + ' ' + (a[a.length - 1]?.constructor?.name || '');
try {
  window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1500));
  gl.texImage2D = (...a) => { out.tex.push('B' + bild + ' K' + cam + ' Image ' + masse(a)); return tI(...a); }; gl.texSubImage2D = (...a) => { out.tex.push('B' + bild + ' K' + cam + ' Sub ' + masse(a)); return tS(...a); }; gl.texStorage2D = (...a) => { out.tex.push('B' + bild + ' K' + cam + ' Neu ' + a.slice(1).join(',')); return tT(...a); };
  E('REBUILD = false; running = true; paused = false; SG.on = false; SG.armed = true; lightsT = 99');
  const neu = () => { for (const p of P) if (!bekannt.has(p.cacheKey)) { bekannt.add(p.cacheKey); const w = []; E('scene').traverse(o => { for (const m of [].concat(o.material || [])) { const q = R.properties.get(m).programs; if (q && [...q.values()].includes(p)) w.push((o.name || o.type) + '#' + o.geometry?.id + ' ' + m.type + ' n:' + m.name + ' sicht ' + o.visible + ' trans ' + m.transparent + ' ud ' + Object.keys(m.userData) + '/' + Object.keys(o.userData)); } }); out.prog.push('B' + bild + ' K' + cam + ' ' + p.name + ' ' + p.type + ' x' + w.length + ' ' + [...new Set(w)].slice(0, 2).join(' | ')); } };
  let t = E('last') + 17; for (const k of [0, 1, 2, 3, 0]) { cam = k; E('S').cam = k; for (bild = 0; bild < (k ? 30 : 45); bild++) { E('tick')(t += 16.67, true); neu(); } }
  out.v = E('pl').v; out.stand = E('raceState');
} finally { delete gl.texImage2D; delete gl.texSubImage2D; delete gl.texStorage2D; window.requestAnimationFrame = raf; window.__qcF = qc; raf(E('frame')); }
const z = {}; for (const x of out.tex) z[x.replace(/^B\d+ /, '')] = (z[x.replace(/^B\d+ /, '')] || 0) + 1; out.texZahl = z; out.tex = out.tex.slice(0, 12); return out;
