// Klickt die Wege des Menüs im echten Spiel durch: node tools/menue/weg.js <a|b|c> [ordner] [q|h] [lang]
// a = Pause und Einstellungen, b = Neustart und Beenden, c = Ergebnis und nächstes Rennen
const { spiel } = require('../textur/spiel.js'); const fs = require('fs');
(async () => {
  const [w = 'a', o = '', m = 'q', lang = ''] = process.argv.slice(2); if (o) fs.mkdirSync(o, { recursive: true });
  const { b, p, ev } = await spiel({ w: m === 'q' ? 915 : 412, h: m === 'q' ? 412 : 915, dpr: 1, handy: true, query: '?qc=none', lang });
  const W = ms => p.waitForTimeout(ms);
  await p.waitForFunction(() => window.__race, null, { timeout: 90000 });
  const st = () => ev("['settings','pause','results','menu','loading'].filter(k=>!document.querySelector('#'+k).classList.contains('hidden')).join()+' seite='+M3.pg+' lauf='+running+' pause='+paused+' gfx='+S.gfx+' '+(TRK&&TRK.name)");
  const K = async (sel, warte = 700) => { const r = await p.evaluate(s => { const l = [...document.querySelectorAll('.m3s button, .m3s a, .m3s [data-m]')].filter(e => e.getClientRects().length); const e = s[0] === '[' ? l.find(x => x.matches(s)) : l.find(x => x.textContent.trim().toLowerCase().includes(s.toLowerCase())); if (!e) return false; e.click(); return true; }, sel); await W(warte); console.log(r ? 'ok  ' : 'FEHLT', sel, '->', await st()); if (o) await p.screenshot({ path: o + '/' + w + '_' + sel.replace(/\W+/g, '_') + '.png' }); };
  console.log('start', await ev("window.__race('Wackersdorf','kart')")); await W(1500);
  if (w === 'a') { await ev('pause()'); await W(300); await K('Alle Einst'); await K('Steuerung'); await K('Voll'); await K('Bild'); await K('Ultra', 5000); await K('Schnell', 5000); await K('[data-m=einstZu]'); await K('Weiterfahren'); }
  if (w === 'b') { await ev('pause()'); await W(300); await K('Neu starten', 2500); await ev('pause()'); await W(300); await K('Rennen beenden', 1500); }
  if (w === 'c') { await ev('window.__results()'); await W(400); await K('Alle '); await K('[data-m=alle]'); await K('Nächste', 14000); await W(8000); console.log(await st()); }
  await b.close();
})();
