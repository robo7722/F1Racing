// Klickt die Wege des Menüs im echten Spiel durch: node tools/menue/weg.js <a|b|c|d|e> [ordner] [q|h] [lang]
// a = Pause und Einstellungen, b = Neustart und Beenden, c = Ergebnis und nächstes Rennen, d = Karriere von der Startseite bis ins Rennen, e = F1 Hub
const { spiel } = require('../textur/spiel.js'); const fs = require('fs');
(async () => {
  const [w = 'a', o = '', m = 'q', lang = ''] = process.argv.slice(2); if (o) fs.mkdirSync(o, { recursive: true });
  const { b, p, ev } = await spiel({ w: m === 'q' ? 915 : 412, h: m === 'q' ? 412 : 915, dpr: 1, handy: true, query: '?qc=none', lang });
  const W = ms => p.waitForTimeout(ms);
  await p.waitForFunction(() => window.__race, null, { timeout: 90000 });
  const st = () => ev("['settings','pause','results','menu','loading'].filter(k=>!document.querySelector('#'+k).classList.contains('hidden')).join()+' seite='+M3.pg+' lauf='+running+' pause='+paused+' gfx='+S.gfx+' '+(TRK&&TRK.name)");
  const K = async (sel, warte = 700) => { const r = await p.evaluate(s => { const l = [...document.querySelectorAll('.m3s button, .m3s a, .m3s [data-m]')].filter(e => e.getClientRects().length); const e = s[0] === '[' ? l.find(x => x.matches(s)) : l.find(x => x.textContent.trim().toLowerCase().includes(s.toLowerCase())); if (!e) return false; e.click(); return true; }, sel); await W(warte); console.log(r ? 'ok  ' : 'FEHLT', sel, '->', await st()); if (o) await p.screenshot({ path: o + '/' + w + '_' + sel.replace(/\W+/g, '_') + '.png' }); };
  if (w < 'd') console.log('start', await ev("window.__race('Wackersdorf','kart')")); await W(1500);
  if (w === 'a') { await ev('pause()'); await W(300); await K('Alle Einst'); await K('Steuerung'); await K('Voll'); await K('Bild'); await K('Ultra', 5000); await K('Schnell', 5000); await K('[data-m=einstZu]'); await K('Weiterfahren'); }
  if (w === 'b') { await ev('pause()'); await W(300); await K('Neu starten', 2500); await ev('pause()'); await W(300); await K('Rennen beenden', 1500); }
  if (w === 'c') { await ev('window.__results()'); await W(400); await K('Alle '); await K('[data-m=alle]'); await K('Nächste', 14000); await W(8000); console.log(await st()); }
  if (w === 'd') {
    await ev("m3zeig('start')"); await W(500); await K('[data-m=karriere]'); await p.fill('.m3in', 'Test Fahrer'); await K('[data-m=kHelm]'); console.log('Name', await p.inputValue('.m3in')); await K('Pro'); await K('Rookie'); await K('Karriere starten', 1200);
    if (await ev("M3.pg === 'auto'")) await K('[data-m=autoOk]', 1200); console.log('Seite', await ev('M3.pg')); await K('Tabelle'); await K('Kalender'); await K('[data-m=zurueck]'); console.log(await st()); await K('[data-m=karriere]', 1200); const wert = () => ev("[CHP.diff, CHP.len].join()"); console.log('Gegner, Länge', await wert()); await K('Niveau der Gegner'); console.log(await wert()); await K('Rennlänge'); console.log(await wert()); await K('Qualifying', 800); await p.waitForFunction(() => window.__stkEval('running'), null, { timeout: 50000 }).catch(() => 0);
    console.log(await st(), await ev("CHP && [CHP.diff, CHP.len, CAREER.name, S.mode].join()")); await ev('pause()'); await W(300); await K('beenden', 1500); console.log(await st());
  }
  if (w === 'e') {
    const h = async n => console.log(n, await ev("[HB.r,HB.ser,HB.pg,document.querySelector('#hub').classList.contains('hidden')?'zu':'offen',M3.pg,document.querySelectorAll('#hub .xrs,#hub .xnw').length].join()"));
    const k = async s => { await p.evaluate(s => { const l = [...document.querySelectorAll(s)].filter(e => e.getClientRects().length); if (!l[0]) console.log('fehlt', s); (l[0] || { click() { throw new Error('fehlt ' + s); } }).click(); }, s).catch(e => console.log('FEHLT', s)); await W(500); };
    await k('.m3s [data-m=hub]'); await h('auf'); for (const r of ['t', 'r', 'n', 'k', 'f']) { await k(`#hub [data-m=hbR][data-v=${r}]`); await h('Reiter ' + r); }
    await k('#hub [data-m=hbR][data-v=k]'); await h('Kalender');
    for (const f of ['F1', 'F2', 'ALL']) { await p.evaluate(f => { const l = [...document.querySelectorAll('#hub .xchip')].filter(e => e.getClientRects().length); console.log(l.length); const x = l[['ALL', 'F1', 'F2'].indexOf(f)]; x && x.click(); }, f); await W(300); console.log(f, await p.evaluate(() => [...document.querySelectorAll('#hub .xchip')].map(e => e.textContent + (e.classList.contains('on') ? '*' : '')).join())); }
    await k('#hub-rl'); await W(1500); await h('neu geladen');  await k('#hub [data-m=hbR][data-v=r]'); await k('#hub .xrs'); console.log('aufgeklappt', await p.evaluate(() => { const e = document.querySelector('#hub .xrs'); return e ? e.offsetHeight : 'keine Ergebnisdaten'; }));
    if (o) await p.screenshot({ path: o + '/hub_auf.png' }); await k('#hub [data-m=hbR][data-v=f]'); await W(400); await k('#hub [data-m=hbFahr]'); await h('fahren'); console.log(await ev('S.track'));
    for (let i = 0; i < 4 && await ev("M3.pg !== 'start'"); i++) await k('.m3s [data-m=zurueck]'); await h('zurück'); await k('.m3s [data-m=hub]'); await p.keyboard.press('Escape'); await W(400); await h('Escape zu');
  }
  await b.close();
})();
