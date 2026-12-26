/* Woraus besteht der Hintergrund, den man beim Fahren sieht? Strahlen durch das Band um den Horizont, 12 Blicke rund um die Strecke,
   nur Treffer weiter als 350 m. Zählt je Werkstoff: foto = eigene Textur, GEZ = per Code gezeichnet, farbe = einfarbig, shader = Textur im Shader.
   In einer offenen Strecke (dauer.sh js) nutzbar, baut nichts neu. */
await 0; const ev = window.__stkEval, R = {}, N = ev('N'), DS = ev('DS'), cam = ev('camera'), sc = ev('trackGroup'), T = ev('THREE'), TEX = ev('TEX');
const nam = new Map(); for (const k in TEX) if (TEX[k] && TEX[k].isTexture) { nam.set(TEX[k], k); if (TEX[k].source) nam.set(TEX[k].source, k); }
const rc = new T.Raycaster(), M = []; sc.traverse(o => { if (o.isMesh && o.visible) M.push(o); }); let all = 0;
for (let b = 0; b < 12; b++) { const s = b * N * DS / 12, a = window.__tAt(s, 0), c = window.__tAt(s + 30, 0); cam.position.set(a[0], a[1] + 1.2, a[2]); cam.lookAt(c[0], a[1] + 1.2, c[2]); cam.updateMatrixWorld(true);
  for (let x = -.95; x < 1; x += .1) for (const y of [.01, .03, .06, .1, .15]) { rc.setFromCamera(new T.Vector2(x, y), cam); rc.camera = cam; let h; try { h = rc.intersectObjects(M, false); } catch (e) { continue; }
    const q = h.find(i => { const m = Array.isArray(i.object.material) ? i.object.material[0] : i.object.material; return m && m.visible !== false && !(m.transparent && m.opacity < .5) && !i.object.userData.bg; }); if (!q || q.distance < 350) continue; all++;
    const m = Array.isArray(q.object.material) ? q.object.material[q.face.materialIndex || 0] : q.object.material, mp = m.map; const k = mp ? (mp.userData.gez ? 'GEZ:' : 'foto:') + (nam.get(mp) || nam.get(mp.source) || mp.userData.gez || '?') : (m.onBeforeCompile && m.onBeforeCompile.toString().length > 20 ? 'shader:' : 'farbe:') + (m.color ? m.color.getHexString() : '') + (q.object.name ? ' ' + q.object.name : ''); const e = R[k] = R[k] || [0, 0, q.point.toArray().map(Math.round)]; e[0]++; e[1] = Math.max(e[1], Math.round(q.distance)); } }
return JSON.stringify({ all, R: Object.entries(R).sort((a, b) => b[1][0] - a[1][0]).slice(0, 22) });
