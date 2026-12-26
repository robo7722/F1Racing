// Spielbilder für die Kritiker-Mappe; Aufruf: bash tools/pruefen/dauer.sh js mad tools/pruefen/mappen/mad.js
await 0; document.querySelectorAll('body *').forEach(e=>{if(!e.children.length&&/QC-Bot|Nur Werkzeuge/.test(e.textContent)){let p=e;while(p.parentElement&&p.parentElement!==document.body&&p.parentElement.textContent.length<90)p=p.parentElement;p.style.visibility='hidden'}});
// [Name, Meter, quer, Höhe, Ziel-Meter, quer, Höhe, Bildwinkel]; Fotos meist vom Rundgang, teils gegen die Fahrtrichtung
const V=[
['01_startgerade',5255,3,1.6,5340,2,7,60],['02_kurve1_2',238,-3,1.6,300,40,3,60],['03_rundbau',392,3,1.6,300,2,6,60],['04_berg_vor_schikane',1165,0,1.6,1240,3,4,60],
['05_schikane_tunnel',1296,4,1.7,1372,8,4,60],['06_schikane_rueckblick',1352,-1,1.7,1255,2,5,60],['07_unterfuehrung1',1458,0,1.6,1405,0,5,60],['08_stuetzmauer',1548,1,1.6,1480,0,4,60],
['09_palmen',1652,-2,1.6,1590,2,4,60],['10_tribuene_kurve8',1690,2,1.6,1760,-8,5,60],['11_kurve10',1945,-2,1.6,2015,-6,5,60],['12_kurve11_rueckblick',2078,-4,1.6,2025,0,4,60],
['13_bruecke_blau',2255,0,1.6,2170,0,4,60],['14_monumental_eingang',2262,-3,1.6,2325,2,5,60],['15_monumental',2560,-1,1.8,2470,-10,4,60],['16_monumental_ausgang',2700,-3,1.6,2770,-1,4,60],
['17_kurve13_zeltdaecher',2985,-12,8,2900,0,3,60],['18_kurve13_lack',3016,-14,1.7,3075,8,4,60],['19_bruecke_gelb',3120,2,1.6,3190,0,5,60],['20_unterfuehrung2',3775,0,1.6,3830,0,5,60],
['21_kurve20',4478,3,1.6,4535,6,6,60],['22_kurve22',4950,-2,1.6,5010,2,6,60],];
const NUR=window.__NUR;window.__NUR=null; // __NUR=['05','06']: nur diese Blicke
for(const [n,...v] of V){if(NUR&&NUR.length&&!NUR.some(x=>n.startsWith(x)))continue;__view(...v);await new Promise(r=>setTimeout(r,900));await shot('mp_'+n)} return 'ok'
