// Anschluss freier Bandenzüge (ZWALL) an die feste Bande: seitlicher Abstand und Höhenstufe am wirklich gezeichneten Netz.
// Aufruf in offener Strecke: bash tools/pruefen/dauer.sh js <strecke> tools/pruefen/bandenstufe.js
// Zeile: Zug, Ende, Meter, Seite, Abstand zum nächsten festen Bandenpunkt (m), Höhe fest minus frei (m)
await 0; return window.__stkEval(`(()=>{const o=[],W0=[];const v=new THREE.Vector3();
trackGroup.traverse(m=>{if(!m.isMesh||m.isInstancedMesh||!m.userData.strip||!m.geometry.attributes.position)return;const p=m.geometry.attributes.position;m.updateMatrixWorld(true);W0.push([m,p])});
ZWALL.forEach((z,k)=>{if(!z.Y)return;for(const e of [0,z.length-1]){const [x,zz]=z[e],[d,j]=nearestDist(x,zz),lat=(x-PX[j])*RX[j]+(zz-PZ[j])*RZ[j],s=lat<0?-1:1,W=s<0?WL:WR,b=s<0?1:2;
let best=[99,0];for(let q=-15;q<=15;q++){const i=(j+q+N)%N;if((NOWALL[i]&b)&&(NOWALL[(i-1+N)%N]&b))continue;const h=Math.hypot(PX[i]+RX[i]*s*W[i]-x,PZ[i]+RZ[i]*s*W[i]-zz);if(h<best[0])best=[h,i]}
if(best[0]>12){o.push(k+' '+(e?'Ende':'Anfang')+' m'+(j*DS).toFixed(0)+' '+(s<0?'L':'R')+' keine feste Bande nahe');continue}
const i=best[1],ex=PX[i]+RX[i]*s*W[i],ez=PZ[i]+RZ[i]*s*W[i];let yo=null,dd=9;const oben=z.Y[e]-.02+TH.wallH;for(const [m,p] of W0)for(let a=0;a<p.count;a++){if(Math.abs(p.getX(a)-ex)>.4||Math.abs(p.getZ(a)-ez)>.4)continue;const y=p.getY(a)-oben;if(Math.abs(y)<Math.abs(dd))dd=y}
const lq=(ex-x)*RX[j]+(ez-zz)*RZ[j],ll=(ex-x)*TX[j]+(ez-zz)*TZ[j];o.push(k+' '+(e?'Ende':'Anfang')+' m'+(j*DS).toFixed(0)+' '+(s<0?'L':'R')+' quer '+lq.toFixed(2)+' laengs '+ll.toFixed(2)+' Stufe '+dd.toFixed(2)+(Math.abs(lq)>.4||Math.abs(dd)>.12?'  <<<':''))}});return o.join('\\n')})()`)
