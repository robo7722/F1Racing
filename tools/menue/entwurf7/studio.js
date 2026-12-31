// Entwurf 7: nimmt das echte Studio auf, die LED-Wand zeigt die gewählte Strecke. Aufruf: node studio.js <ordner> <strecke:fahrer:x,y,z:tx,ty,tz:fov> …
const { spiel, ROOT } = require('../../textur/spiel.js'), fs = require('fs'), out = process.argv[2];
const HZ = { mc: .56, spa: .55, sgp: .56, vegas: .55 };
(async () => {
  const { b, p, ev } = await spiel({ w: 915, h: 412, dpr: 1, query: '?qc=none' });
  await p.waitForFunction(() => typeof window.__race === 'function', null, { timeout: 300000 });
  await ev('window.__noPre=true;window.__noWarm=true;S.sound=false;S.music=false;1');
  for (const a of process.argv.slice(3)) {
    const [k, code, c, t, fov, ser, name, tx0, ty0, tw] = a.split(':');
    await ev(`(async()=>{ if(${JSON.stringify(ser || 'f1')}!==SER)setSeries(${JSON.stringify(ser || 'f1')},1); const d=ALL.find(c=>c.code===${JSON.stringify(code)})||ALL[0]; S.driver=d.code; if(HIST_CAR[d.team]&&!HIST.tpl[d.team])await histLoad(d.team); if(!SHOW.scene)initShowroom(); SHOW.team=null; showroomTeam(d.team); return 1})()`);
    await p.waitForTimeout(+process.env.WARTE||3500);
    const r = await ev(`(async()=>{
      const NACHT=['sgp','vegas','jed','qat','bhr'], k=${JSON.stringify(k)}, W=SHOW.wall, cv=W.cv, g=cv.getContext('2d'), w=cv.width, h=cv.height;
      if(k!=='wand'){ const im=new Image(); im.src='textures/menue/st_'+k+'.webp'; await im.decode();
      window.__norender=true; g.setTransform(1,0,0,1,0,0); g.globalAlpha=1; g.globalCompositeOperation='source-over'; g.filter='none'; g.shadowBlur=0;
      const HZ=${JSON.stringify(HZ)}[k]||.52, s=w*1.12/im.width, dh=im.height*s, y0=h*(1-3.6/13.75)-HZ*dh;   /* Horizont des Bildes auf Augenhöhe der Kamera: die Straße läuft in den Studioboden */
      g.fillStyle='#000'; g.fillRect(0,0,w,h); g.filter='brightness('+(NACHT.includes(k)?1.35:1.02)+') saturate(1.06)'; g.drawImage(im,(w-im.width*s)/2,y0,im.width*s,dh); g.filter='none';
      if(y0>0){g.drawImage(cv,0,Math.ceil(y0),w,3,0,0,w,Math.ceil(y0)+1);}
      const N=${JSON.stringify(name || '')}; if(N){ const f=new FontFace('Arc','url(tools/menue/entwurf7/archivo.woff2)',{weight:'100 900',stretch:'62% 125%'}); await f.load(); document.fonts.add(f); g.fontStretch='expanded'; g.fillStyle='#fff'; g.textBaseline='alphabetic'; let q=300; g.font='800 '+q+'px Arc'; const ml=${JSON.stringify(+tw || 900)}; q=Math.min(300,q*ml/g.measureText(N).width); g.font='800 '+q+'px Arc'; g.fillText(N,${+tx0 || 560},${+ty0 || 330}); }
      SHOW.scene.traverse(o=>{ if(o.isMesh&&o.geometry.parameters&&o.geometry.parameters.width===44&&o.geometry.parameters.height>13&&!o.userData.fein){ W.tx.colorSpace=THREE.SRGBColorSpace; W.tx.anisotropy=8; o.material=new THREE.MeshBasicMaterial({map:W.tx,toneMapped:false,fog:false}); o.userData.fein=1; } if(o.isMesh&&o.geometry&&o.geometry.parameters&&o.geometry.parameters.width===44&&(Math.abs(o.rotation.y)>1||o.geometry.parameters.height<13))o.visible=false; if(o.isMesh&&o.material.uniforms&&o.material.uniforms.farbe&&o.material.blending===THREE.AdditiveBlending)o.visible=false; });
      W.tx.needsUpdate=true; } window.__norender=true; if(SHOW.stage)SHOW.stage.visible=true;
      const C=SHOW.cam, o=[C.position.toArray().map(v=>+v.toFixed(1)),C.fov]; C.position.set(${c}); C.fov=${fov}; C.aspect=1830/824; C.lookAt(${t}); if(C.clearViewOffset)C.clearViewOffset(); C.updateProjectionMatrix(); C.updateMatrixWorld(true);
      renderer.setPixelRatio(1); renderer.setSize(1830,824,false); const on=ENVP.on,et=ENVP.tex; ENVP.on=true; if(SHOW.env)ENVP.tex=SHOW.env; studioZeichnen(); ENVP.tex=et; ENVP.on=on;
      const u=renderer.domElement.toDataURL('image/png'); window.__norender=false; return [u,JSON.stringify([o,SHOW.cars.map(x=>[x.code,x.g.visible,x.g.position.toArray().map(v=>+v.toFixed(1))])])]})()`);
    fs.writeFileSync(`${out}/${k}_${code}.png`, Buffer.from(r[0].split(',')[1], 'base64')); console.log(k, r[1].slice(0, 300));
  }
  await b.close();
})().catch(e => { console.log('FEHLER', String(e).slice(0, 400)); process.exit(1); });
