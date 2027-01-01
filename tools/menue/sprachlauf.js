// Sammelt unübersetzte Texte aller neuen Menüseiten: node tools/menue/sprachlauf.js <m|r> <ordner>   (m = Menüs, r = Pause und Ergebnis)
const { spiel } = require('../textur/spiel.js'); const fs = require('fs');
(async () => {
  const [w, o] = process.argv.slice(2); fs.mkdirSync(o, { recursive: true });
  const { b, p, ev } = await spiel({ w: 915, h: 412, dpr: 1, handy: true, query: '?qc=none', lang: 'en' });
  const W = ms => p.waitForTimeout(ms); await p.waitForFunction(() => window.__race && window.__spT, null, { timeout: 60000 });
  await p.evaluate(() => { window.__spOffen = new Set(); }); let n = 0;
  const G = async a => { try { await ev('(()=>{' + a + '})()'); } catch (e) { console.log('FEHLER', a, String(e).slice(0, 120)); } await W(350); await p.screenshot({ path: `${o}/${w}${String(n++).padStart(2, '0')}.png` }); };
  if (w === 'm') {
    for (const m of ['race', 'tt']) { await G(`MENU.mode='${m}';m3zeig('start')`); await G("m3zeig('rennen')"); await G("m3zeig('einstellen')"); }
    await G("MENU.mode='race';m3zeig('klasse')"); await G("showScreen('name')"); await G("MENU.mode='race';m3zeig('strecke')"); await G("m3zeig('auto')"); await G("M3A.klasse('leg')"); await G("M3A.klasse('kart')"); await G("M3A.klasse('f1')");
    await G("showScreen('name')"); await G("window.__season('kart');m3zeig('karriere')"); await G("m3zeig('saison')"); for (const r of ['table', 'cal']) await G(`M3A.kReiter('${r}')`);
    await G("window.__season('f1');m3zeig('karriere')"); await G("m3zeig('saison')"); for (const r of ['table', 'cal', 'up']) await G(`M3A.kReiter('${r}')`);
    await G("CHP.done=true;CHP.finalPos=1;m3zeig('saison');M3A.kReiter('race')"); await G("CHP.finalPos=4;m3zeig('saison')"); await G("CHP=null;MENU.mode='career';careerPickTeam('f2')");
    await G("m3zeig('start');document.querySelector('.m3s [data-m=hub]').click()"); for (const r of ['t', 'r', 'n', 'f']) await G(`M3A.hbR('${r}')`); await G('M3A.hbAlle()'); await G('M3A.hbKal()');
  } else {
    await ev("window.__race('Wackersdorf','kart')"); await W(1500); await G('pause()');
    await p.evaluate(() => [...document.querySelectorAll('.m3s button,.m3s a')].filter(e => e.getClientRects().length && /setting/i.test(e.textContent))[0]?.click()); await W(400); n++;
    const t = await p.evaluate(() => [...document.querySelectorAll('.m3s [data-m=bereich],.m3s [data-m=reiter],.m3s [data-m=eTab]')].length); console.log('Reiter', t);
    for (let i = 0; i < t; i++) { await p.evaluate(i => document.querySelectorAll('.m3s [data-m=bereich],.m3s [data-m=reiter],.m3s [data-m=eTab]')[i].click(), i); await W(300); await p.screenshot({ path: `${o}/r_e${i}.png` }); }
    await G('window.__results()'); await G('M3A.alle && M3A.alle()');
  }
  const l = await p.evaluate(() => [...window.__spOffen]); fs.writeFileSync(`${o}/offen_${w}.json`, JSON.stringify(l, null, 0)); console.log(w, l.length); await b.close();
})();
