// Boxengasse geschlossen? Waagerechte Strahlen von der Streckenmitte zur Boxenseite (alle 4 m, zwei Höhen):
// meldet Stücke, an denen keine gezeichnete Absperrung an der Aufprallgrenze (WL/WR) steht. 
// Neubau: JS=boxendicht.js bash tools/pruefen/lauf.sh <strecke> <port>; in offener Strecke: window.__OFFEN = 1 davor.
if (!window.__OFFEN) { window.__stkEval('S.sound=false;S.music=false;1'); await window.__race(window.__build(window.__K), 'f1'); }
const erg = window.__stkEval(`(() => { const R = new THREE.Raycaster(), sd = pitSideDbg, W = sd < 0 ? WL : WR, bit = sd < 0 ? 1 : 2, O = []; trackGroup.updateMatrixWorld(true);
  trackGroup.traverse(o => { if (!o.isMesh || o.isInstancedMesh || !o.material || !o.geometry) return; let q = o; while (q) { if (q.visible === false && !q.userData.lodTeil) break; q = q.parent; } if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere(); O.push([o, o.geometry.boundingSphere.clone().applyMatrix4(o.matrixWorld)]); });
  const Z = [], alle = [];
  for (let s = -760; s <= 560; s += 4) { const i = ((Math.round(s / DS) % N) + N) % N, w = W[i], e = FLAT ? 0 : ELEV[i] || 0; let d = 999;
    for (const h of [.35, .8]) { const p = new THREE.Vector3(PX[i], e + h, PZ[i]), v = new THREE.Vector3(RX[i] * sd, 0, RZ[i] * sd); R.set(p, v); R.near = HW[i] * .6; R.far = w + 40; R.camera = camera;
      const N2 = O.filter(([, b]) => R.ray.distanceSqToPoint(b.center) < b.radius * b.radius && b.center.distanceTo(p) - b.radius < R.far).map(x => x[0]); const T = R.intersectObjects(N2, false).filter(t => t.face && Math.abs(t.face.normal.y) < .7)[0]; if (T) d = Math.min(d, T.distance); }
    alle.push([s, +w.toFixed(1), d > 900 ? null : +d.toFixed(1)]);
    if (d > w + 2.6) Z.push([s, +w.toFixed(1), d > 900 ? null : +d.toFixed(1), NOWALL[i] & bit ? 1 : 0]); }
  let L = []; for (const z of Z) { const l = L[L.length - 1]; if (l && z[0] - l.bis <= 4) { l.bis = z[0]; l.n++; } else L.push({ von: z[0], bis: z[0], n: 1, grenze: z[1], sicht: z[2], nowall: z[3] }); }
  return JSON.stringify({ seite: sd, netze: O.length, probe: alle.filter((_, k) => k % 30 === 0), L }); })()`);
return 'BOXENDICHT ' + window.__K + ' ' + erg;
