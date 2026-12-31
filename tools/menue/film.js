// Kurze Spielaufnahmen fürs Menü, Bild für Bild gerechnet (auch ohne Grafikkarte ruckelfrei).
// Aufruf: window.__FILM = {ab: Streckenmeter, n: Bilder, kam: 'mit'|'drohne'|'front', …} davor,
// dann python3 tools/pruefen/probe.py <strecke> --race --script <datei> --size 1098x496. Bilder stehen in res.json.
const E = window.__stkEval, F = Object.assign({ ab: 300, n: 100, fps: 25, kam: 'mit', q: .9 }, window.__FILM), raf = window.requestAnimationFrame, qc = window.__qcF;
await shot('warm');
window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1200));
const out = { bilder: [], info: {} };
try {
  E('REBUILD = false; running = true; paused = false; SG.on = false; SG.armed = true; lightsT = 99; window.__plAI = true; profBot = buildProfile(45.5, VTOP, 44, KR); 1');
  const L = E('N') * 2, pl = E('pl'), pos = () => ((pl.d % L) + L) % L; let t = performance.now() + 1e4, k = 0;
  E('S').cam = 0; E('tick')(t, true);
  // zügig bis zum Startpunkt der Aufnahme fahren, ohne zu zeichnen
  const ziel = F.ab; let vor = pos(); while (k++ < 60 * 240) { E('step')(1 / 60); const p = pos(); if (vor < ziel && p >= ziel && k > 120) break; vor = p; }
  out.info = { schritte: k, d: pl.d, v: pl.v, L };
  const cv = E('renderer').domElement, g = (a, b, u) => a + (b - a) * u, glatt = u => u * u * (3 - 2 * u);
  E('updateMeshes')(1 / 60); for (let i = 0; i < 20; i++) E('updateMeshes')(1 / 30);
  let kx = null;
  for (let i = 0; i < F.n; i++) {
    const u = i / (F.n - 1), s = pos(), A = (d, l, h) => { const q = window.__tAt(((d % L) + L) % L, l); return [q[0], q[1] + h, q[2]]; };
    let p, z; const y = pl.y ?? 0, w = F.w || {};
    if (F.kam === 'drohne') { p = A(g(w.s0, w.s1, u), g(w.l0, w.l1, u), g(w.h0, w.h1, u)); z = A(g(w.z0, w.z1, u), g(w.a0 || 0, w.a1 || 0, u), w.zh || 1); }
    else { const lat = pl.lat ?? 0; p = A(s + g(w.v0, w.v1, u), lat + g(w.l0, w.l1, u), g(w.h0, w.h1, u)); z = A(s + g(w.z0 ?? 0, w.z1 ?? 0, u), lat + (w.a ?? 0), w.zh || .7); }
    window.__camFix = { p, t: z, fov: g(w.f0 || 40, w.f1 || w.f0 || 40, u) };
    for (let j = 0; j < 2; j++) { t += 500 / F.fps; if (j) E('tick')(t, true); else E('step')(.5 / F.fps); }
    const d = cv.toDataURL('image/jpeg', F.q); out.bilder.push(d);
  }
} catch (e) { out.fehler = String(e && e.stack || e).slice(0, 500); }
finally { window.requestAnimationFrame = raf; window.__qcF = qc; }
return out;
