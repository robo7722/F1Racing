// Bildtakt nachstellen (node tools/pruefen/bildtakt.js): Displaytakt, Arbeit je Bild, Abstand der gezeichneten Bilder; ohne Begrenzung, 3.13 und 3.14
// Bildtakt nachstellen: vsync-Folge, Arbeit je Bild (ms), Abstand der gezeichneten Bilder
function alt(){let last=0;return now=>{const d=now-last;if(d>0&&d<13.5)return false;last=now;return true}}
function neu(){const P={last:0,raw:0,mn:1e3,n:0,takt:8};return now=>{const d0=now-P.raw;P.raw=now;if(d0>2&&d0<P.mn)P.mn=d0;if(++P.n>=60){P.takt=P.mn;P.mn=1e3;P.n=0}
 if(!(P.takt>9.3&&P.takt<13.5)){const d=now-P.last;if(d>0&&d<13.5)return false}P.last=now;return true}}
function v314(){const P={last:0,raw:0,R:new Array(16).fill(16.7),n:0};return now=>{const d=now-P.raw;P.raw=now;if(d>4&&d<40)P.R[P.n++&15]=d;
 const t=Math.max(8,Math.min(...P.R)),k=t<10.9?2:1;if(now-P.last<(k-.5)*t&&now>P.last)return false;P.last=now;return true}}
function lauf(name,hz,work,gate,jit=0){let t=0,frei=0,L=[],prev=null;let s=1;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<6000;i++){const h=typeof hz==='function'?hz(t):hz;t+=1000/h;if(frei>t+1000/h)continue; // verpasster Takt
  const now=t+(r()-.5)*jit;if(gate(now)){if(prev!==null)L.push(t-prev);prev=t;frei=Math.max(t,frei)+work(r)}}
 const H={};for(const x of L){const k=x.toFixed(1);H[k]=(H[k]||0)+1}const m=L.reduce((a,b)=>a+b,0)/L.length;
 console.log(name.padEnd(34),(1000/m).toFixed(0)+' FPS',Object.entries(H).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([k,v])=>k+':'+(100*v/L.length).toFixed(0)+'%').join(' '))}
const W=(a,b)=>r=>a+(r()<.08?b:r()*2);
for(const [n,g] of [['ohne',()=>()=>true],['3.13',neu],['3.14',v314]]){
 for(const hz of [60,80,96,120])lauf(n+' '+hz+'Hz 10ms',hz,W(10,8),g());
 lauf(n+' 120Hz Zittern 4',120,W(10,8),g(),4);
 lauf(n+' 120Hz 6ms',120,W(5,4),g());lauf(n+' 120Hz 14ms',120,W(13,6),g());lauf(n+' 60Hz Zittern 5',60,W(10,5),g(),5);
 lauf(n+' 120/60 Wechsel',t=>(t/700|0)%2?120:60,W(10,8),g());
 lauf(n+' 120/96/80/60',t=>[120,96,80,60][(t/900|0)%4],W(10,8),g());}
