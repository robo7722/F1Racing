// Spielbilder für die Kritiker-Mappe; Aufruf: bash tools/pruefen/dauer.sh js mex tools/pruefen/mappen/mex.js
await 0; document.querySelectorAll('body *').forEach(e=>{if(!e.children.length&&/QC-Bot|Nur Werkzeuge/.test(e.textContent)){let p=e;while(p.parentElement&&p.parentElement!==document.body&&p.parentElement.textContent.length<90)p=p.parentElement;p.style.visibility='hidden'}});
// [Name, Meter, quer, Höhe, Ziel-Meter, quer, Höhe, Bildwinkel]; Namen mit Zahl wie die Fotos gleicher Nummer, alle aus Kameras, die es im Spiel gibt
const V=[
['01_stadion_kurve13',3690,-3,1.5,3622,-30,6,60],['02_haupttribuene_boxen',30,-30,11,-110,14,7,65],['03_boxen_von_haupttribuene',-60,-24,9,60,14,5,65],['04_stadion_von_oben',3671,-44,15,3608,14,3,72],
['05_stadion_lack',3575,4,2,3660,-10,5,65],['06_stadion_durchfahrt',3658,-5,1.6,3745,-4,8,50],['07_kurve4_6_rueckblick',1010,-22,9,1160,0,2,60],['08_kurve5_tribuene',1100,-4,1.8,1116,8,1.6,60],
['09_kurve1_2',905,-22,9,1000,0,1,60],['11_kurve5_tribuenenblick',1165,-24,8,1060,6,2,65],['12_startgerade_baeume',455,-18,7,600,16,7,60],
['14_stadion_innen',3590,-4,1.6,3650,25,5,45],];
const NUR=window.__NUR;window.__NUR=null; // __NUR=['05','06']: nur diese Blicke
for(const [n,...v] of V){if(NUR&&NUR.length&&!NUR.some(x=>n.startsWith(x)))continue;__view(...v);await new Promise(r=>setTimeout(r,900));await shot('mp_'+n)} return 'ok'
