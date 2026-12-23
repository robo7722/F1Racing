// Mehrere Strecken NACHEINANDER in einer Sitzung (ohne Neuladen): je Strecke Bilder und der Speicherstand NACH dem Wechsel.
// Zeigt, was beim Streckenwechsel liegen bleibt – Einzelstarts (aufnahme.js) sehen das nicht. Anlass (v3.10): Leucht- und Reliefkarten der Fassaden und der
// Foto-Asphalt jeder besuchten Strecke wurden nie freigegeben.
//   node tools/grafik/streckenwechsel.js <Ausgabeordner> "<Strecke>:<wetter>[:<ansicht>;<ansicht>…]" … [Schalter]
//   Ansichten wie bei aufnahme.js:  s,kamera  (fährt)  ·  fix:s:quer:höhe:s2:quer2:höhe2  (Standbild)
//   Schalter: --gfx high|ultra|low   --size 1280,720   --handy   --ser f1|f2|kart   --seed 7   --pre "<js>" (vor dem ersten Rennen)
//   Beispiel: node tools/grafik/streckenwechsel.js bilder "Singapur:dry:400,0" "Monza:dry:300,0;fix:306:5:1.1:314:-1.5:0.5" "Singapur:dry:400,0"
// Ergebnis: PNG je Ansicht (<nr>_<strecke>_…png, dazu Zeichenaufrufe/Dreiecke/Programme des Bildes) und wechsel.json. Je Strecke:
//   gpuTexturen/programme   Zähler von three.js (renderer.info)
//   szene                   Texturen, die an Materialien der Szene hängen (Schätzung wie in aufnahme.js)
//   resteVorigeStrecke      Texturen der VORIGEN Strecke mit userData.own, die jetzt nicht mehr in der Szene hängen, aber noch eine GL-Textur besitzen
//   gpu                     GL-Buchführung (gerechnet aus den WebGL-Aufrufen, siehe gpuspeicher.js): Texturen und Renderpuffer, die wirklich noch angelegt sind
// Mit F1_WURZEL=/pfad/zu/anderer/arbeitskopie läuft das Spiel aus DIESER Kopie (Vorher-Stand).
const fs = require('fs'); const path = require('path'); const { einbauen, lesen } = require('./gpuspeicher.js'); einbauen();
const { spiel } = require(path.join(process.env.F1_WURZEL ? path.resolve(process.env.F1_WURZEL) : path.resolve(__dirname, '../..'), 'tools/textur/spiel.js'));
const SZENE = `(() => { const R = renderer, seen = new Set(), own = []; let by = 0, n = 0;
  const sz = t => { const im = t.image, w = im && (im.width || im.videoWidth), h = im && (im.height || im.videoHeight); return w ? w * h * 4 * (t.generateMipmaps !== false && t.minFilter !== THREE.LinearFilter && t.minFilter !== THREE.NearestFilter ? 1.33 : 1) : 0; };
  const add = t => { if (!t || !t.isTexture || seen.has(t)) return; seen.add(t); const b = sz(t); if (!b) return; n++; by += b; if (t.userData.own) own.push(t); };
  scene.traverse(o => { if (!o.material) return; for (const m of [].concat(o.material)) { for (const k in m) add(m[k]); if (m.uniforms) for (const k in m.uniforms) add(m.uniforms[k] && m.uniforms[k].value); } });
  const vor = window.__ownVor || [], rest = vor.filter(t => !seen.has(t) && R.properties.get(t).__webglTexture); let rb = 0; for (const t of rest) rb += sz(t);
  window.__ownVor = own; for (const t of seen) if (!t.isRenderTargetTexture && sz(t)) R.initTexture(t);   /* wie nach dem Vorwärmen im Spiel (warmUpTrack): alle Texturen der Szene liegen auf der Grafikkarte – die Werkzeuge überspringen das Vorwärmen (__noWarm) */
  return { strecke: TRK.name, wetter: WX.cur, szene: { texturen: n, geschaetztMB: Math.round(by / 1048576), eigene: own.length }, resteVorigeStrecke: { anzahl: rest.length, MB: Math.round(rb / 1048576), von: vor.length } }; })()`;
(async () => {
  const a = process.argv.slice(2), flag = n => { const i = a.indexOf('--' + n); if (i < 0) return null; const v = a[i + 1]; a.splice(i, 2); return v; }, sw = n => { const i = a.indexOf('--' + n); if (i < 0) return false; a.splice(i, 1); return true; };
  const handy = sw('handy'), gfx = flag('gfx') || 'high', size = (flag('size') || (handy ? '915,412' : '1280,720')).split(',').map(Number), ser = flag('ser') || '', pre = flag('pre') || '', seed = +(flag('seed') ?? 7);
  const [out, ...folge] = a; fs.mkdirSync(out, { recursive: true }); const res = { gfx, handy, fenster: size.join('x'), folge: [] };
  const { b, p, ev } = await spiel({ w: size[0], h: size[1], dpr: handy ? 3 : 1, handy, seed, query: '?qc=none' });
  await p.waitForFunction(() => typeof window.__race === 'function', null, { timeout: 300000 }); await p.waitForTimeout(1200);
  const T0 = Date.now(), T = () => ((Date.now() - T0) / 1000).toFixed(0) + ' s';
  await ev(`if (S.gfx !== ${JSON.stringify(gfx)}) { S.gfx = ${JSON.stringify(gfx)}; applyGfx(); } window.__noWarm = true; S.sound = false; S.music = false; if (window.__reseed) { const bt0 = buildTrack; buildTrack = function (...q) { window.__reseed(); return bt0.apply(this, q); }; }
    ${pre}; 1`);
  let nr = 0;
  for (const st of folge) { const q0 = st.split(':'), trk = q0[0], wx = q0[1] || 'dry', vs = q0.slice(2).join(':'); nr++;
    await ev(`window.__wxForce = ${JSON.stringify(wx)}; 1`);
    const ok = await p.evaluate(([t, s]) => window.__race(t, s || undefined), [trk, ser]); console.log(T(), nr, trk, wx, 'Rennen läuft:', ok);
    await p.evaluate(() => [...document.querySelectorAll('div')].filter(d => d.textContent.trim().startsWith('QC-Bot') && d.children.length < 4).forEach(d => d.style.display = 'none'));
    await ev(`raceState = 'race'; raceTime = 20; SG.go = true; window.__plAI = true; profBot = buildProfile(45.5 * WX.grip, VTOP, 44 * WX.brk, KR); document.querySelector('#lights').classList.add('hidden'); document.querySelector('#sgHint').classList.add('hidden'); document.body.classList.add('ptNoHud'); document.querySelector('#hud').style.visibility = 'hidden'; document.querySelector('#controls').style.display = 'none'; 1`);
    const e = { nr, ...(await ev(SZENE)), bilder: [] }, name = nr + '_' + trk.toLowerCase().replace(/[^a-z0-9]+/g, '') + '_' + wx;
    for (const v of vs.split(';').filter(Boolean)) {   /* gleiche Ansichten wie aufnahme.js */
      let f;
      if (v.startsWith('fix:')) { const q = v.slice(4).split(':').map(Number), s = q[0];
        await ev(`S.cam = 0; { const put = (c, s, lat) => { const q = trackAt(s, lat); c.x = q.x; c.z = q.z; c.h = q.h; c.steer = 0; c.sx = c.sz = 0; c.yawKick = 0; c.idx = q.i; c.sPrev = modL(s); projectCar(c); c.d = modL(s); c.sPrev = modL(s); c.v = 0; c.stuckT = 0; };
          put(pl, ${s} + 14, -1.5); cars.filter(c => c !== pl).forEach((c, k) => put(c, ${s} + 26 + k * 11, (k % 2 ? -1 : 1) * 2.6)); }
          window.__view(${q.join(',')}); raceState = 'lights'; window.__frame(30, 33); raceState = 'race'; 1`);
        f = path.join(out, `${name}_fix${Math.round(q[0])}_${q[2]}.png`); await p.screenshot({ path: f }); await ev(`window.__camFix = null; 1`);
      } else { const [s, cam = 0] = v.split(',').map(Number);
        await ev(`S.cam = ${cam}; { const put = (c, s, lat) => { const q = trackAt(s, lat); c.x = q.x; c.z = q.z; c.h = q.h; c.steer = 0; c.sx = c.sz = 0; c.yawKick = 0; c.idx = q.i; c.sPrev = modL(s); projectCar(c); c.d = modL(s); c.sPrev = modL(s); c.stuckT = 0; c.wrongT = 0; c.v = Math.min((c === pl ? profBot : profAI)[c.idx] * 0.9, 80); };
          put(pl, ${s}, 0); camH = pl.h; cars.filter(c => c !== pl).forEach((c, k) => put(c, ${s} + (k < 3 ? 16 + k * 13 : -(12 + (k - 3) * 12)), (k % 2 ? 1 : -1) * 2.4)); }
          window.__norender = true; window.__frame(40, 33); window.__norender = false; window.__frame(3, 33); 1`);
        f = path.join(out, `${name}_${s}_cam${cam}.png`); await p.screenshot({ path: f }); }
      const m = await ev(`(() => { const I = renderer.info; I.autoReset = false; I.reset(); (composer ? composer.render(0) : renderPlain()); const r = { aufrufe: I.render.calls, dreiecke: I.render.triangles, programme: I.programs.length }; I.autoReset = true; return r; })()`);   /* Summe über alle Durchgänge eines Bildes (Schatten, Welt, Auto, Nachbearbeitung) */
      e.bilder.push({ ansicht: v, bild: path.basename(f), ...m }); console.log(T(), f, JSON.stringify(m)); }
    Object.assign(e, await lesen(p)); res.folge.push(e); console.log(T(), JSON.stringify({ ...e, gpu: { ...e.gpu, arten: undefined } }));
    await ev(`toMenu(); 1`); await p.waitForTimeout(900); }
  fs.writeFileSync(path.join(out, 'wechsel.json'), JSON.stringify(res, null, 1)); console.log(T(), 'fertig:', path.join(out, 'wechsel.json'));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
