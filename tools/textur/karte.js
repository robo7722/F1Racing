#!/usr/bin/env node
/* Neigungskarten des Automodells:  node tools/textur/karte.js MER F2_ITA   ->  tools/textur/.cache/karte_<f1|f2>_{oben,seite}.png
   Rot = Normale nach oben (0..1), Grün = Normale quer (Betrag), Blau = Teileklasse · 40. Ausschnitt wie <K>_oben_ganz.png (300 px/m) bzw. wie der Seitenbogen (linke Seite, 366 px/m).
   Zeigt vor dem Setzen eines Aufklebers, ob er auf einer Fläche liegt, die in diese Richtung schaut. */
const { spiel, ROOT } = require('./spiel'); const fs = require('fs'), path = require('path');
(async () => { const { b, ev } = await spiel({ w: 640, h: 400, query: '?nobake' });
  for (const tk of process.argv.slice(2)) { const r = await ev(`(() => { const tk = __arg, tp = teamTemplate(tk), k = LIVMAN[tk].kind, R = renderer, g = tp.lods[0].gloss, at = Object.keys(g.attributes);
      const Z0 = k === 'f2' ? -2.6 : -2.45, Z1 = Z0 + 5.6, YT = k === 'f2' ? 1.2 : 1.12, c = at.find(a => /cls/i.test(a)) || at.find(a => /^aC/.test(a));
      const mt = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: (c ? 'attribute float ' + c + ';' : '') + 'varying vec3 n; varying float k; void main(){ n = normal; k = ' + (c || '0.0') + '; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }', fragmentShader: 'varying vec3 n; varying float k; void main(){ vec3 m = normalize(n); gl_FragColor = vec4(max(m.y, 0.0), abs(m.x), k * 40.0 / 255.0, 1.0); }' });
      const bl = new THREE.MeshBasicMaterial({ color: 0, side: THREE.DoubleSide }), sc = new THREE.Scene(); sc.add(new THREE.Mesh(g, mt)); if (tp.lods[0].matte) sc.add(new THREE.Mesh(tp.lods[0].matte, bl));
      const out = [], one = (w, h, cam) => { const T = new THREE.WebGLRenderTarget(w, h); R.setRenderTarget(T); R.setClearColor(0, 1); R.clear(); R.render(sc, cam); const p = new Uint8Array(w * h * 4); R.readRenderTargetPixels(T, 0, 0, w, h, p); R.setRenderTarget(null);
        const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const x = cv.getContext('2d'), im = x.createImageData(w, h); for (let j = 0; j < h; j++) im.data.set(p.subarray((h - 1 - j) * w * 4, (h - j) * w * 4), j * w * 4); x.putImageData(im, 0, 0); out.push(cv.toDataURL()); };
      const o = new THREE.OrthographicCamera(-1.15, 1.15, Z1, Z0, 0.1, 20); o.position.set(0, 10, 0); o.up.set(0, 0, 1); o.lookAt(0, 0, 0); o.updateMatrixWorld(); one(690, 1680, o);
      const s = new THREE.OrthographicCamera(-Z1, -Z0, YT, 0, 0.1, 20); s.position.set(10, 0, 0); s.up.set(0, 1, 0); s.lookAt(0, 0, 0); s.updateMatrixWorld(); one(2048, 512, s);
      return [k, at.join(), c, ...out]; })()`, tk); console.log(tk, r[0], r[1], r[2]);
    fs.mkdirSync(path.join(ROOT, 'tools/textur/.cache'), { recursive: true }); ['oben', 'seite'].forEach((n, i) => fs.writeFileSync(path.join(ROOT, 'tools/textur/.cache/karte_' + r[0] + '_' + n + '.png'), Buffer.from(r[3 + i].split(',')[1], 'base64'))); }
  await b.close(); })().catch(e => { console.error('FEHLER', e); process.exit(1); });
