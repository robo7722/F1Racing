// Bilder der Erklärbildschirme aufnehmen: node tools/menue/introbilder.js <ordner> <ers|up> [--en]
// ers: echte Rennansicht mit gezündetem ERS (Taste leuchtet, Batterie sinkt) · up: Upgrade-Seite der Karriere mit gekauften Stufen
const { spiel } = require('../textur/spiel.js'); const fs = require('fs');
(async () => {
  const o = process.argv[2], was = process.argv[3], en = process.argv.includes('--en'), n = was + (en ? '_en' : ''); fs.mkdirSync(o, { recursive: true });
  const { b, p, ev } = await spiel({ w: 915, h: 412, dpr: 2, handy: true, query: '?qc=none', lang: en ? 'en' : '' });
  await p.waitForFunction(() => window.__race, null, { timeout: 90000 });
  await p.addStyleTag({ content: 'body > div[style*="99999"] { display: none !important; }' });
  if (was === 'up') {
    await ev("MENU.mode='career';window.__season('f1');CAREER.up.earned=140;CAREER.up.spent=70;CAREER.up.lv.engine=2;CAREER.up.lv[UPG[0].id]=2;CAREER.up.lv[UPG[1].id]=1;MENU.seTab='up';showScreen('season');1"); await p.waitForTimeout(3500);
    console.log(n, await p.evaluate(() => JSON.stringify(['#upList', '.setabs'].map(s => { const e = document.querySelector(s), r = e && e.getBoundingClientRect(); return r && [s, r.x, r.y, r.width, r.height].map(v => v.toFixed ? +v.toFixed() : v); })))); await p.screenshot({ path: `${o}/${n}.png` });
  } else {
    /* Zeichenschleife anhalten und von Hand weiterdrehen: sonst läuft die Kamera dem umgesetzten Auto davon. Kamera wie Verfolgeransicht. */
    await ev("S.driver='LEC';1"); await p.evaluate(() => window.__race('Barcelona', 'f1')); await p.waitForTimeout(1500);
    await p.evaluate(() => { window.requestAnimationFrame = () => 0; }); await p.waitForTimeout(1200);
    await ev("REBUILD=false;running=true;paused=false;SG.on=false;SG.armed=true;lightsT=99;window.__plAI=true;profBot=buildProfile(45.5,VTOP,44,KR);S.cam=0;window.__t=performance.now()+1e4;tick(__t,true);for(let k=0;k<360;k++)step(1/60);1");
    for (const [i, d] of [[1, 520]]) {
      await ev(`(()=>{ const setz=(c,g,l,v)=>{const a=trackAt(g,l);Object.assign(c,{d:g,lat:l,x:a.x,z:a.z,h:a.h,idx:a.i,v,yawR:0,steer:0,yawKick:0,sx:0,sz:0,latV:0});};
        const stell=()=>{setz(pl,${d},0,82);pl.bat=.68;pl.boosting=true;cars.filter(c=>c!==pl).forEach((c,k)=>setz(c,${d}+(k?-60-k*25:20),k?0:2.4,76));};
        const A=(q,l,h)=>{const a=window.__tAt(${d}+q,l);return[a[0],a[1]+h,a[2]];}; window.__camFix={p:A(-5.4,0,1.9),t:A(14,0,.4),fov:62};
        scene.traverse(o=>{if(o.isSprite&&Math.abs(o.position.y-2)<.01)o.material.visible=false;}); stell();for(let k=0;k<20;k++)updateMeshes(1/30);
        for(let j=0;j<4;j++){stell();__t+=16;tick(__t,true);} document.querySelector('#bBoost').classList.add('on');return 1;})()`);
      await p.waitForTimeout(300); console.log(n, i, await ev("JSON.stringify([pl.v,pl.boosting,pl.d,raceState])")); await p.screenshot({ path: `${o}/${n}${i}.png` });
    }
  }
  await b.close();
})().catch(e => { console.error('ABBRUCH', e.message); process.exit(1); });
