// Spielbilder für die Kritiker-Mappe; Aufruf: bash tools/pruefen/dauer.sh js mia tools/pruefen/mappen/mia.js
await 0; document.querySelectorAll('body *').forEach(e=>{if(!e.children.length&&/QC-Bot|Nur Werkzeuge/.test(e.textContent)){let p=e;while(p.parentElement&&p.parentElement!==document.body&&p.parentElement.textContent.length<90)p=p.parentElement;p.style.visibility='hidden'}});
// [Name, Meter, quer, Höhe, Ziel-Meter, quer, Höhe, Bildwinkel]; Namen mit Zahl wie die Fotos gleicher Nummer, alle aus Kameras, die es im Spiel gibt
const V=[
['01_start_rueckblick',178,-1,2.5,20,0,4,28],['02_terrassenhaus_ziellinie',5262,6,1.8,5221,-19,5,28],['03_haupttribuene_boxen',5290,-9,6,5400,28,10,60],['04_kurve1_klub_rueckblick',290,-17,2.5,150,6,5],
['05_kurve1_tribuene',262,8,1.6,215,-18,5,35],['06_veloce_bruecke',990,0,1.8,900,0,4,45],['08_marina_pavillon',1520,0,1.8,1570,-40,3,45],
['09_marina_tribuene',1445,24,7,1450,-28,4,55],['10_gegengerade',4000,0,1.8,3900,0,3,40],['11_anbremszone_kurve17',4440,-2,1.5,4300,3,2],['12_kurve17_tribuene',4905,0,1.8,4840,18,6,28],
['13_klub_kurve19',5000,-6,1.6,5035,40,8,50],['14_kurve18_uebersicht',4960,22,9,5080,-5,1,50],['15_kurve16_bande',3460,0,1.6,3395,0,2,45]];
const NUR=window.__NUR;window.__NUR=null; // __NUR=['05','06']: nur diese Blicke
for(const [n,...v] of V){if(NUR&&NUR.length&&!NUR.some(x=>n.startsWith(x)))continue;__view(...v);await new Promise(r=>setTimeout(r,900));await shot('mp_'+n)} return 'ok'
