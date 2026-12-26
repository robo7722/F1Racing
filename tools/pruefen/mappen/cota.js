// Spielbilder für die Kritiker-Mappe; Aufruf: bash tools/pruefen/dauer.sh js cota tools/pruefen/mappen/cota.js
await 0; document.querySelectorAll('body *').forEach(e=>{if(!e.children.length&&/QC-Bot|Nur Werkzeuge/.test(e.textContent)){let p=e;while(p.parentElement&&p.parentElement!==document.body&&p.parentElement.textContent.length<90)p=p.parentElement;p.style.visibility='hidden'}});
// [Name, Meter, quer, Höhe, Ziel-Meter, quer, Höhe, Bildwinkel, ohne Autos]; Namen mit Zahl wie die Fotos gleicher Nummer, alle aus Kameras, die es im Spiel gibt
const V=[
['01_start_huegel',5330,0,.9,130,0,9,11,1],['02_kurve1_huegel',165,-14,9,300,12,12,34],['03_start_ziel_rueckblick',150,8,24,5410,3,2,24],['04_boxenfront',5452,5,1.6,5452,-24,6,28,1],
['07_kurve9_tribuene',1690,-4,1.3,1780,34,5,50],['08_schwarze_bruecke',1790,24,14,1990,6,2,50],
['09_kurve12_tribuene',3370,-6,1.8,3400,20,4,45],['10_kurve15_tribuene',3985,-3,1.5,4090,18,6,50],['11_kurve15_ausgang',4060,-2,1.5,4140,16,4,50],['12_turm_buehne',4215,-3,1.8,4330,22,14,70],
['13_kurve12_turm',3425,52,20,3640,14,4,50],['14_kurve19',4750,18,8,4830,-26,4,30],['15_kurve20',4790,14,8,4960,-8,3,26]];
const autos=an=>window.__stkEval(`scene.children.forEach(o=>{if(o!==trackGroup&&!o.isLight&&o.type==='Group')o.scale.setScalar(${an?1:1e-4})});1`);
const FO=window.__stkEval('camera.fov');const NUR=window.__NUR;window.__NUR=null; // __NUR=['05','06']: nur diese Blicke
for(const [n,...v] of V){if(NUR&&NUR.length&&!NUR.some(x=>n.startsWith(x)))continue;__view(...v.slice(0,6));__camFix.fov=v[6];autos(!v[7]);await new Promise(r=>setTimeout(r,900));await shot('mp_'+n)} __camFix.fov=FO;autos(1);return 'ok'
