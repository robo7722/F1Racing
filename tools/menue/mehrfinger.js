// Prüft den Kamerawechsel mit mehreren Fingern: node tools/menue/mehrfinger.js
// Lenken und Gas bleiben gehalten, dazu wird der Kameraknopf getippt; jede Berührung muss genau einmal schalten, die gehaltenen Tasten bleiben gedrückt.
const { spiel } = require('../textur/spiel.js');
(async () => {
  const { b, p, ev } = await spiel({ w: 915, h: 412, dpr: 1, handy: true, query: '?qc=none' }); let fehler = 0;
  await p.waitForFunction(() => window.__race, null, { timeout: 90000 }); await ev("window.__race('Wackersdorf','kart')"); await p.waitForTimeout(2500); await ev('(SG.on = false, layoutControls())');   // ohne Start-Minispiel, sonst fehlen die Lenkpfeile
  const c = await p.context().newCDPSession(p); const F = {};
  const mitte = id => p.evaluate(i => { const r = document.getElementById(i).getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }, id);
  const sende = type => c.send('Input.dispatchTouchEvent', { type, touchPoints: Object.values(F) });
  const ab = async (n, id) => { F[n] = { ...await mitte(id), id: n }; await sende('touchStart'); await p.waitForTimeout(150); };
  const auf = async n => { const x = F[n]; delete F[n]; await c.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: Object.keys(F).length ? [x] : [] }); await p.waitForTimeout(150); };
  const st = () => ev('[S.cam, +inp.L, +inp.gas, +inp.brakeR].join()');
  const soll = async (text, was) => { const i = await st(); if (i !== was) fehler++; console.log(i === was ? 'ok    ' : 'FEHLER', text, i, 'soll', was); };
  await ev('S.cam = 0'); await soll('Start', '0,0,0,0');
  await ab(1, 'camBtn'); await auf(1); await p.waitForTimeout(500); await soll('ein Finger, kurz', '1,0,0,0');
  await ab(1, 'camBtn'); await p.waitForTimeout(1400); await auf(1); await p.waitForTimeout(500); await soll('ein Finger, lange gehalten', '2,0,0,0');
  await ab(1, 'bGas'); await ab(2, 'bL'); await soll('Gas und Lenken gehalten', '2,1,1,0');
  await ab(3, 'camBtn'); await soll('dazu Kamera, dritter Finger', '0,1,1,0'); await auf(3); await p.waitForTimeout(500); await soll('Kamera losgelassen', '0,1,1,0');
  await ab(3, 'camBtn'); await auf(3); await p.waitForTimeout(400); await soll('noch einmal Kamera', '1,1,1,0'); await auf(2); await auf(1); await soll('alle Finger weg', '1,0,0,0');
  await p.evaluate(() => document.getElementById('camBtn').click()); await soll('Maus oder Gamepad', '2,0,0,0');
  console.log(fehler ? fehler + ' Fehler' : 'alles ok'); await b.close(); process.exit(fehler ? 1 : 0);
})().catch(e => { console.log('ABBRUCH', String(e).slice(0, 300)); process.exit(1); });
