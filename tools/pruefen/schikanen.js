/* Schikanen-Strafe aller Strecken: rechnet je Strecke nur Linie und Krümmung (kein Aufbau), listet die Zonen und fährt sie viermal:
   auf der geraden Sehne (abgekürzt), Mitte, außen herum, innen mit 3 m neben dem Rand. Ausgabe je Zone [von, bis, Strafen Sehne/Mitte/außen/innen], in Klammern der gesparte Weg in Metern.
   In einer offenen Strecke laufen lassen und sie danach schließen, die Streckendaten sind hinterher überschrieben. */
await 0; return window.__stkEval(`(()=>{
const src=buildTrack.toString(),a=src.indexOf('const curve = new THREE.CatmullRomCurve3(TRK.hd.pts'),b=src.indexOf('KERB = new Uint8Array(N)'),O={};raceState='race';if(a<0||b<a)return 'Quelltext nicht gefunden';
for(const key of Object.keys(TRACKS)){const T=TRACKS[key];if(!T.hd||!T.hd.pts)continue;TRK=T;TH=THEMES[T.theme];eval(src.slice(a,b));CUTZ=[];
if(key==='monza')CUTZ.push([Math.round(590/DS),Math.round(790/DS)],[Math.round(1816/DS),Math.round(1968/DS)]);schikanenZonen(key);
const f=([A,B],art)=>{const c={idx:A,lat:0,v:0,cutZ:-1,cutD:0,pen:0,finished:false},n=400;let mg=0;const p=[PX[A],PZ[A]],q=[PX[B],PZ[B]];for(let k=0;k<=n+20;k++){
if(art===0){const u=Math.min(1,k/n),x=p[0]+(q[0]-p[0])*u,y=p[1]+(q[1]-p[1])*u;let m=1e9,j=A;for(let i=A-8;i<=B+8;i++){const g=(i+N)%N,d=(PX[g]-x)**2+(PZ[g]-y)**2;if(d<m){m=d;j=g}}c.idx=j;c.lat=(x-PX[j])*RX[j]+(y-PZ[j])*RZ[j];c.v=Math.hypot(q[0]-p[0],q[1]-p[1])/n/.02}
else{const i=A+Math.round((B-A)*Math.min(n,k)/n);c.idx=i;c.lat=art===1?0:(art===2?-1:1)*Math.sign(KS[i])*(HW[i]+3);c.v=(B-A)*DS/n/.02}
if(k>n)c.idx=(B+4)%N;cutCheck(c,.02);mg=Math.max(mg,c.cutG||0)}return c.pen+(art===0||art===2?'('+Math.round(mg)+')':'')};
O[key]=CUTZ.map(z=>[Math.round(z[0]*DS),Math.round(z[1]*DS),[0,1,2,3].map(r=>f(z,r)).join('/')].join(' '))}
return JSON.stringify(O)})()`);
