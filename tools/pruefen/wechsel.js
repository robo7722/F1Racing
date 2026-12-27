/* Streckenwechsel wie beim Spieler: viele Strecken nacheinander in EINER Sitzung bauen. Meldet Aufbaufehler und eine Kennzahl je Strecke (fester Zufall),
   damit sich zwei Läufe mit verschiedener Reihenfolge vergleichen lassen: Weichen sie ab, wird Zustand von der vorigen Strecke vererbt.
   Aufruf: python3 tools/pruefen/probe.py <erste> --script <datei mit window.__REIHE = [...]; davor> */
const out = [];
for (const k of window.__REIHE) {
  let s = 12345; Math.random = () => (s = s * 16807 % 2147483647) / 2147483647;
  try { await window.__build(k); } catch (e) { out.push({ k, fehler: String(e.stack || e).slice(0, 400) }); continue; }
  out.push({ k, ...window.__stkEval(`(()=>{let netze=0,ecken=0,inst=0;trackGroup.traverse(o=>{if(o.isMesh){netze++;if(o.isInstancedMesh)inst+=o.count;else if(o.geometry.attributes.position)ecken+=o.geometry.attributes.position.count;}});return{netze,ecken,inst}})()`) });
  console.log('gebaut ' + k + ' ' + JSON.stringify(out[out.length - 1]));
}
return out;
