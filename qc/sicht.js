/* Ist ein Gebäude während der Fahrt von der Strecke aus zu sehen? (Regel vom 23.12.2026: nur sichtbare Gebäude bearbeiten)
   Aufruf (Sitzungsskript): V="window.__PT=[['Name',x,z,höhe,halbe_breite],…];" bash lauf2.sh sicht.js <port> <strecke>
   Ergebnis je Gebäude: [Name, sichtbare Standorte, geprüfte Standorte, größter Sehwinkel in Grad, bester Streckenmeter, kleinste Entfernung mit Sicht]
   Standorte alle 25 m in 1,2 m (Cockpit) und 3,2 m (Verfolger) Höhe, nur Blick nach vorn (±60°). Durchsichtiges und Laub verdecken nicht (im Zweifel „sichtbar“). */
const ev = window.__stkEval, KEY = window.__K; ev(`window.__noWarm=true; S.sound=false; S.music=false; 1`); await window.__build(KEY); window.__PTX = window.__PT || [];
return ev(`(() => { trackGroup.updateMatrixWorld(true); const dicht = []; trackGroup.traverse(o => { if (!o.isMesh || o.isInstancedMesh) return; const m = [].concat(o.material)[0]; if (!m || m.transparent || m.alphaTest > 0) return; dicht.push(o); if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere(); });
  const rb = new THREE.Raycaster(), A = new THREE.Vector3(), D = new THREE.Vector3(), aus = [];
  for (const [name, x, z, h, r] of window.__PTX) { const y = placeY(x, z), ziele = []; for (const [dx, dz] of [[0, 0], [r, 0], [-r, 0], [0, r], [0, -r]]) for (const f of [.55, 1]) ziele.push([x + dx, y + h * f, z + dz]); let n = 0, g = 0, w = 0, wo = -1, nah = 1e9;
    for (let i = 0; i < N; i += Math.max(1, Math.round(25 / DS))) { const j = (i + 1) % N, tx = PX[j] - PX[i], tz = PZ[j] - PZ[i], l = Math.hypot(tx, tz) || 1, ex = x - PX[i], ez = z - PZ[i], e = Math.hypot(ex, ez); if (e > 1500 || (ex * tx + ez * tz) / l / e < .5) continue; g++; let auf = false;
      for (const hh of [1.2, 3.2]) { if (auf) break; A.set(PX[i], ELEV[i] + hh, PZ[i]); for (const q of ziele) { D.set(q[0] - A.x, q[1] - A.y, q[2] - A.z); const d = D.length(); D.divideScalar(d); rb.set(A, D); rb.near = .5; rb.far = Math.max(1, d - r - 3); if (!dicht.some(o => rb.intersectObject(o, false).length)) { auf = true; break; } } }
      if (auf) { n++; const a = Math.atan2(2 * r, e) * 57.3; if (a > w) { w = a; wo = Math.round(i * DS); } nah = Math.min(nah, e); } }
    aus.push([name, n, g, +w.toFixed(1), wo, nah < 1e9 ? Math.round(nah) : null]); }
  return JSON.stringify(aus); })()`);
