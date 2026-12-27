await 0; const E=window.__stkEval; E('REBUILD=true');
return JSON.stringify(E(`(()=>{const r={n:0,fest:0,frei:0,durch:[],fern:[],weit:0,zw:ZWALL.length};const seg=[];for(const Z of ZWALL)for(let k=0;k+1<Z.length;k++)seg.push([...Z[k],...Z[k+1]]);
const X=(a,b,c,d,e,f,g,h)=>{const q=(c-a)*(h-f)-(d-b)*(g-e);if(Math.abs(q)<1e-9)return 0;const t=((e-a)*(h-f)-(f-b)*(g-e))/q,u=((e-a)*(d-b)-(f-b)*(c-a))/q;return t>=0&&t<=1&&u>=0&&u<=1;};
const save=pl;const bmp=bump;for(let i=0;i<N;i+=5)for(const sd of[-1,1])for(const w of[.35,1.2]){const c=pl;const p=trackAt(i*DS,0);c.x=p.x;c.z=p.z;c.idx=p.i;c.h=p.h-sd*w;c.v=1;c.sx=c.sz=0;c.wallCd=9;c.zpB=-1;projectCar(c);const h0=c.h;const sx=Math.sin(h0),sz=Math.cos(h0);let hit=0,x0,z0,k=0,tr=0;
for(;k<400;k++){x0=c.x;z0=c.z;c.h=h0;c.x+=sx*.7;c.z+=sz*.7;const ex=c.x,ez=c.z;projectCar(c);wallCheck(c,.0001);if(Math.hypot(c.x-ex,c.z-ez)>.02){hit=1;break;}}
r.n++;if(!hit){r.weit++;continue;}const cr=seg.some(s=>X(p.x,p.z,c.x,c.z,...s));let d=1e9;for(const s of seg){const vx=s[2]-s[0],vz=s[3]-s[1],l=vx*vx+vz*vz||1,t=Math.max(0,Math.min(1,((c.x-s[0])*vx+(c.z-s[1])*vz)/l));d=Math.min(d,Math.hypot(c.x-s[0]-vx*t,c.z-s[1]-vz*t));}
const side=c.lat>=0?1:-1,nw=NOWALL[c.idx]&(side>0?2:1),df=Math.abs(wallAt(c.idx,side)-Math.abs(c.lat));if(cr)r.durch.push(Math.round(i*DS)+(sd>0?'r':'l'));if(d<4.5)r.frei++;else if(!nw&&df<4.5)r.fest++;else r.fern.push(Math.round(i*DS)+(sd>0?'r':'l')+Math.round(d)+'/'+Math.round(df));}
r.dN=r.durch.length;r.fN=r.fern.length;r.durch=r.durch.slice(0,25);r.fern=r.fern.slice(0,25);return r;})()`));
