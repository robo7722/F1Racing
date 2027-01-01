// Nimmt die Klassenseite je Klasse auf (LED-Wand): node tools/menue/klassenwand.js <ordner>
const { spiel } = require('../textur/spiel.js'); const fs = require('fs');
(async () => {
  const o = process.argv[2]; fs.mkdirSync(o, { recursive: true });
  const { b, p, ev } = await spiel({ w: 915, h: 412, dpr: 1, handy: true, query: '?qc=none' });
  p.on('pageerror', e => console.log('FEHLER', e.message));
  await p.waitForFunction(() => window.__race, null, { timeout: 90000 });
  await ev("showScreen('series')"); await p.waitForTimeout(1500);
  for (const k of ['kart', 'f2', 'f1', 'leg']) {
    const da = await p.evaluate(k => { const e = document.querySelector(`#serCards [data-ser=${k}]`); if (e) e.click(); return !!e; }, k);
    await p.waitForTimeout(6000); await p.screenshot({ path: `${o}/${k}.png` }); console.log(k, da, await ev("[MENU.scr, SHOW.wall.kl].join()"));
  }
  await b.close();
})();
