/* Abkürzen außerhalb der Schikanen (abkCheck), alle Strecken, ohne Aufbau: je Kurve M Mitte, R innerer Randstein (1,4 m über der Linie), A außen 6 m neben der Bahn (alle 0 s)
   und S gerade Sehne vom Kurvenanfang bis zum Ende. Ausgabe: falsche Strafen, Sehnen [Meter, Gewinn, Strafe], zurückgesetzte Fahrten. Strecke danach schließen, die Daten sind überschrieben. */
await 0; return JSON.stringify(window.__stkEval(`(()=>{
const src=buildTrack.toString(),a=src.indexOf('const curve = new THREE.CatmullRomCurve3(TRK.hd.pts'),b=src.indexOf('KERB = new Uint8Array(N)'),O={};raceState='race';if(a<0||b<a)return 'Quelltext nicht gefunden';let reset=0;const alt=resetCar;resetCar=c=>{reset++;c.x=PX[c.idx];c.z=PZ[c.idx];c.aus=1};
for(const key of Object.keys(TRACKS)){const T=TRACKS[key];if(!T.hd||!T.hd.pts)continue;TRK=T;TH=THEMES[T.theme];eval(src.slice(a,b));reset=0;
const lauf=P=>{const c={idx:P[0][2],lat:0,v:36,pen:0,x:P[0][0],z:P[0][1],abk:null};for(let p=1;p<P.length&&!c.aus;p++){const n=Math.max(1,Math.ceil(Math.hypot(P[p][0]-P[p-1][0],P[p][1]-P[p-1][1])/.6));for(let s=1;s<=n&&!c.aus;s++){c.x=P[p-1][0]+(P[p][0]-P[p-1][0])*s/n;c.z=P[p-1][1]+(P[p][1]-P[p-1][1])*s/n;c.idx=nearestIdx(c.x,c.z,c.idx,40);c.lat=(c.x-PX[c.idx])*RX[c.idx]+(c.z-PZ[c.idx])*RZ[c.idx];abkCheck(c,.0167)}}return c};
const pt=(i,q)=>{i=(i+N)%N;return [PX[i]+RX[i]*q,PZ[i]+RZ[i]*q,i]},rund=f=>lauf([...Array(N)].map((_,i)=>pt(i,f(i))));
const S=new Float32Array(N);for(let i=0;i<N;i++){let u=0;for(let k=-8;k<=8;k++)u+=clamp(KS[(i+k+N)%N]*150,-1,1);S[i]=u/17}
const r={M:rund(()=>0).pen,R:rund(i=>S[i]*(HW[i]+1.4)).pen,A:rund(i=>-S[i]*(HW[i]+6)).pen,rs:reset,S:[]};reset=0;
for(let i=0;i<N;){if(Math.abs(KS[i])<1/150){i++;continue}let j=i,w=0;const s=Math.sign(KS[i]);while(j<N&&KS[j]*s>1/250){w+=Math.abs(KS[j])*DS;j++}if(w>.6){const c=lauf([pt(i-10,0),pt(j+10,0),pt(j+30,0)]);r.S.push([Math.round(i*DS),c.aus?'zurück':Math.round(c.abkG||0),c.pen].join('/'))}i=j+1}
O[key]=r}resetCar=alt;return O})()`));
