// Spielbilder für die Kritiker-Mappe; Aufruf: bash tools/pruefen/dauer.sh js nos tools/pruefen/mappen/nos.js
await 0; document.querySelectorAll('body *').forEach(e=>{if(e.children.length<4&&/QC-Bot|Nur Werkzeuge/.test(e.textContent))e.style.display='none'});
const V=[['01_t13_tribuene_m40',40,0,1.6,110,8,4],['02_hatzenbach_m760',760,0,1.6,810,0,1.5],['03_flugplatz_m2380',2380,0,1.6,2440,0,2],
['04_aremberg_kies_m3800',3800,1.5,1,3835,-6,1],['05_fuchsroehre_m4180',4180,1,1.7,4230,0,1.5],['04b_postbruecke_m3915',3915,3,1.7,3965,0,1.5],['06b_metzgesfeld_m6050',6050,-3,1.7,6100,0,1.5],['14b_pflanzgarten_m15000',15000,1,1.7,15050,0,1.5],['06_adenauer_forst_m5170',5170,0,1.6,5215,0,1.5],
['07_wehrseifen_blick_breidscheid_m7640',7640,0,1.8,7700,0,2],['08_breidscheid_m7800',7800,2,1.9,7850,0,2],['09_anstieg_randstein_m9400',9400,0,1.6,9450,0,2],
['10_karussell_einfahrt_m11990',11990,0,1.7,12030,6,0],['11_karussell_mitte_m12030',12030,0,1.7,12068,5,0],['12_wippermann_m13540',13540,0,1.6,13590,0,1.5],
['13_bruennchen_m14230',14230,-2,1.7,14290,2,1.5],['14_eiskurve_rueck_m14690',14690,0,1.8,14645,0,1],['15_kleines_karussell_m16890',16890,0,1.7,16930,4,0],
['16_doettinger_hoehe_m18400',18400,0,1.6,18600,0,3],['17_tiergarten_nuerburg_m20040',20040,0,1.6,19787.7,551,5],['18_antoniusbuche_m19880',19880,0,1.6,19787.7,551,5]];
const NUR=window.__NUR;window.__NUR=null;
for(const [n,...v] of V){if(NUR&&NUR.length&&!NUR.some(x=>n.startsWith(x)))continue;window.__view(...v);await new Promise(r=>setTimeout(r,1000));await shot('mp_'+n)} window.__camFix=null; return 'ok'
