// Ladebild prüfen: node tools/menue/ladebild.js <ordner> [--en] [--start=rbr:f1,wac:kart]
// Ohne --start: Standbilder des Streckenmodells für alle Strecken. Mit --start: echter Start samt Tippschritt, Bild im Wartezustand und im Rennen
const { spiel } = require('../textur/spiel.js'); const fs = require('fs');
(async () => {
  const o = process.argv[2], en = process.argv.includes('--en'), st = (process.argv.find(a => a.startsWith('--start=')) || '').slice(8); fs.mkdirSync(o, { recursive: true });
  const { b, p, ev } = await spiel({ w: 915, h: 412, dpr: st ? 2 : 1, handy: true, query: '?nopre&tipp', lang: en ? 'en' : '' });
  await p.waitForFunction(() => window.__race, null, { timeout: 90000 }); await p.waitForTimeout(1500);
  const sicht = () => ev("document.querySelector('#loading').className+' warte='+!!ldWeiter+' lauf='+running+' '+(TRK&&TRK.name)");
  const nur = (process.argv.find(a => a.startsWith('--nur=')) || '').slice(6); if (!st) for (const k of JSON.parse(await ev("JSON.stringify(Object.keys(TRACKS))")).filter(k => !nur || nur.split(',').includes(k))) {
    const r = await ev(`S.track='${k}';loading(true);LD3.a=-.5;LD3.zeichne();[TRACKS['${k}'].name,LD3.m.length,Math.max(...LD3.m.map(v=>v[4])).toFixed(2),(h=>h?(Math.max(...h)-Math.min(...h)).toFixed(0):'-')((TRACKS['${k}'].hd||{}).el)].join('|')`);
    await p.waitForTimeout(250); await p.screenshot({ path: `${o}/${k}.jpg`, type: 'jpeg', quality: 80 }); console.log(k, r); }
  else for (const e of st.split(',')) { const [k, ser] = e.split(':'); const name = k === 'karriere' ? 0 : await ev(`TRACKS['${k}'].name`);
    if (k === 'karriere') { await ev("MENU.mode='career';window.__season('f1');showScreen('season');1"); await p.waitForTimeout(2000); await p.evaluate(() => document.querySelector('#mNext').click()); }   // karriere:x – Saisonseite, echter Hauptknopf
    else await p.evaluate(([n, s]) => { window.__fert = 0; window.__race(n, s).then(() => window.__fert = 1); }, [name, ser]);
    await p.evaluate(() => { let z = performance.now(); window.__hl = 0; const f = t => { window.__hl = Math.max(window.__hl, t - z); z = t; requestAnimationFrame(f); }; requestAnimationFrame(f); });   // längste Pause des Hauptthreads zum Vergleich mit dem Modell
    await p.waitForFunction(() => window.__stkEval('!!ldWeiter||running'), null, { timeout: 400000, polling: 500 }); console.log(e, 'nach dem Laden', await sicht());
    await p.waitForTimeout(2500); console.log('nach 2,5 s', await sicht()); await p.screenshot({ path: `${o}/start_${k}.jpg`, type: 'jpeg', quality: 88 });
    await p.touchscreen.tap(450, 200); await p.waitForTimeout(4000); console.log('nach Tippen', await sicht(), 'Modell', await ev('JSON.stringify(LD3.lauf||null)'), 'Hauptthread längste Pause ms', await p.evaluate(() => Math.round(window.__hl))); await p.screenshot({ path: `${o}/rennen_${k}.jpg`, type: 'jpeg', quality: 88 }); await ev('pause();toMenu();1'); await p.waitForTimeout(2500);   /* zurück ins Menü wie der Spieler, nächster Start ohne Neuladen */ }
  await b.close();
})();
