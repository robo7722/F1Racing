// Spielbilder für die Kritiker-Mappe; Aufruf: bash tools/pruefen/dauer.sh js mad tools/pruefen/mappen/mad.js
await 0; document.querySelectorAll('body *').forEach(e=>{if(!e.children.length&&/QC-Bot|Nur Werkzeuge/.test(e.textContent)){let p=e;while(p.parentElement&&p.parentElement!==document.body&&p.parentElement.textContent.length<90)p=p.parentElement;p.style.visibility='hidden'}});
// [Name, Meter, quer, Höhe, Ziel-Meter, quer, Höhe, Bildwinkel]; Fotos meist vom Rundgang, teils gegen die Fahrtrichtung
const V=[
['01_startgerade',5230,0,1.7,5330,-1,14,60],['02_kurve1_2',238,-3,1.6,300,40,3,60],['03_rundbau',428,3,1.6,345,40,24,60],['04_berg_vor_schikane',1140,0,1.6,1215,3,8,60],
['05_schikane_tunnel',1296,4,1.7,1372,8,4,60],['06_schikane_rueckblick',1326,-1,1.7,1262,7,5,60],['07_unterfuehrung1',1438,0,1.6,1395,0,4,60],['08_stuetzmauer',1548,1,1.6,1480,0,4,60],
['09_palmen',1645,-2,1.6,1585,6,4,60],['10_tribuene_kurve8',1690,2,1.6,1760,-8,5,60],['11_kurve11',2150,2,1.6,2080,2,5,60],['12_kurve11_rueckblick',1950,-3,1.6,1890,-2,5,60],
['13_bruecke_blau',2210,0,1.6,2150,0,5,60],['14_monumental_eingang',2262,-3,1.6,2325,2,5,60],['15_monumental',2560,-1,1.8,2470,-10,4,60],['16_monumental_rueckblick',2868,0,1.6,2800,0,4,60],
['17_kurve13_zeltdaecher',3050,-6,9,2900,0,3,60],['18_kurve13_lack',3078,13,1.7,3030,17,4,60],['19_bruecke_gelb',3182,1,1.7,3130,-3,5,60],['20_unterfuehrung2',3782,1,1.6,3800,-1,6,60],
['21_kurve20',4462,3,1.6,4512,12,6,60],['22_kurve22',4978,-2,1.6,5040,3,6,60],['23_monumental_ausgang',2712,1,1.7,2655,-1,4,60],];
const NUR=window.__NUR;window.__NUR=null; // __NUR=['05','06']: nur diese Blicke
for(const [n,...v] of V){if(NUR&&NUR.length&&!NUR.some(x=>n.startsWith(x)))continue;__view(...v);await new Promise(r=>setTimeout(r,900));await shot('mp_'+n)} return 'ok'
