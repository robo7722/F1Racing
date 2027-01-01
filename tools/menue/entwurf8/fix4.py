f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# 1) Strecke auf der ganzen Wand; Seitenwand auf diesen Seiten aus
i=s.index("  if (MENU.scr === 'track' || MENU.scr === 'race' || MENU.scr === 'title') wallStrecke"); j=s.index('\n',i)
s=s[:i]+"  if (WS_SEITEN.includes(MENU.scr)) wallStrecke(g, now, W); else W.sk = null;"+s[j:]
i=s.index("const WS = {}, WS_FELD"); j=s.index("function wallStrecke",i); s=s[:i]+"const WS = {}, WS_SEITEN = ['title', 'series', 'track', 'race'];\n"+s[j:]
i=s.index("function wallZiel(scr"); j=s.index("// Auswahl-Studio",i)
s=s[:i]+"""function wallZiel(scr, von, auf, ox, oy, W2, H2) {
  const an = WS_SEITEN.includes(scr); if (SHOW.stage && SHOW.w2an !== !an) { SHOW.w2an = !an; for (const o of SHOW.stage.children) if (o.isMesh && Math.abs(o.rotation.y + Math.PI / 2) < .01) o.visible = !an; }
  if (!an || !SHOW.cam) return; const c = (SHOW.wbc ||= SHOW.cam.clone()); c.position.copy(von); c.lookAt(auf); c.aspect = W2 / H2; c.setViewOffset(W2, H2, ox * W2, oy * H2, W2, H2); c.updateProjectionMatrix(); c.updateMatrixWorld(true);
  const p_ = (x, y) => { const p = c.position.clone().set(x * 2 - 1, 1 - y * 2, .5).unproject(c).sub(c.position), t = (-6.5 - c.position.z) / p.z; return [clamp(c.position.x + p.x * t, -22, 22), clamp(c.position.y + p.y * t, 0, 13.75)]; };
  const a = p_(-.03, -.03), b = p_(1.03, -.03), d = p_(.5, 1); SHOW.wr = [(a[0] + 22) / 44 * 1024, (1 - Math.max(a[1], b[1]) / 13.75) * 320, (b[0] + 22) / 44 * 1024, (1 - d[1] / 13.75) * 320]; }
"""+s[j:]
rep("filter = 'saturate(1.4) contrast(1.08) brightness(1.5)'","filter = 'saturate(1.35) contrast(1.08) brightness(1.3)'")
rep("g.restore(); g.lineWidth = 1.2; g.strokeStyle = 'rgba(255,255,255,.7)'; g.strokeRect(x0, y0, bw, bh); }","g.restore(); }")
rep("led.repeat.set(420, 131.25)","led.repeat.set(560, 175)")
# flache Kamera vor der Wand, das Auto steht rechts
i=s.index("  else if (scr === 'title') { _sp.set("); j=s.index('\n',i)
s=s[:i]+"  else if (scr === 'title' || scr === 'series' || scr === 'race') { _sp.set(-0.4, 1.9, 24); _st.set(-0.4, 0.9, 0); ox = scr === 'race' ? -0.27 : -0.2; oy = 0.02; }"+s[j:]
i=s.find("  if (scr === 'race') { _sp.set(")
if i>0:
    j=s.index('\n',i); s=s[:i]+s[j+1:]
# 2) Spiegelung stärker
rep("transparent: true, opacity: .8, fog: false })   /* reines Schwarz","transparent: true, opacity: .5, fog: false })   /* reines Schwarz")
rep("const MIRK = 1.5,","const MIRK = 2.4,")
rep("v = 0.12 + 0.88 * f * f;","v = 0.4 + 0.6 * f;")
# 3) Klassenwahl mit eigener Kategorie Legenden
a="$$('#serCards .scard').forEach(b => b.addEventListener('click',"
i=s.index(a); j=s.index('\n',i)
s=s[:i]+"""if (!stc) { const leg = document.createElement('button'); leg.className = 'tcard scard'; leg.dataset.ser = 'leg'; leg.innerHTML = '<div class="sbig"></div>'; $('#serCards').appendChild(leg); }
  const NAMEN = { f1: 'Formel 1', f2: 'Formel 2', kart: 'Kart', leg: 'Legenden' }, istLeg = () => !!TEAMS[(byCode(S.driver) || ALL[0]).team].hist;
  $$('#serCards .scard').forEach(b => { b.insertAdjacentHTML('beforeend', '<span class="wort">' + NAMEN[b.dataset.ser] + '</span>'); if (!stc) b.classList.toggle('on', b.dataset.ser === (istLeg() ? 'leg' : SER)); });
  $$('#serCards .scard').forEach(b => b.addEventListener('click', () => { const k = b.dataset.ser; if (stc) MENU.startAs = k; else { const leg = k === 'leg'; setSeries(leg ? 'f1' : k); MENU.leg = leg; if (leg !== istLeg()) { const d = ALL.find(c => !!TEAMS[c.team].hist === leg && (!leg || HIST_CAR[c.team]) && !TEAMS[c.team].playerOnly); if (d) { S.driver = d.code; save(); placeOnGrid(); } } MENU.team = (byCode(S.driver) || ALL[0]).team; showroomTeam(MENU.team); showroomWall(MENU.team, ' '); SHOW.on = true; renderTeams(); } $$('#serCards .scard').forEach(x => x.classList.toggle('on', x === b)); }));"""+s[j:]
rep("if ((k === 'team' || k === 'driver' || k === 'track' || k === 'race') && MENU.team","if (k === 'series' && MENU.mode !== 'career') MENU.team ||= (byCode(S.driver) || ALL[0]).team;\n  if ((k === 'series' && MENU.mode !== 'career' || k === 'team' || k === 'driver' || k === 'track' || k === 'race') && MENU.team")
rep("showroomWall(MENU.team, k === 'track' || k === 'race' ? ' ' : null); }","showroomWall(MENU.team, k === 'track' || k === 'race' || k === 'series' ? ' ' : null); }")
# 4) Rennen-Seite neu: alle Einstellungen auf einen Blick; bedient die vorhandenen Knöpfe
rep("function renderMenu() {\n","""function renderRr() {
  const sc = document.getElementById('scrRace'); if (!sc) return; let el = document.getElementById('rr');
  if (!el) { el = document.createElement('div'); el.id = 'rr'; sc.appendChild(el); el.addEventListener('click', e => { const b = e.target.closest('button[data-r]'); if (!b) return; const k = b.dataset.r, d = +b.dataset.d, q = x => document.querySelector(x), ring = l => { const i = l.findIndex(x => x.classList.contains('on')); l[(i + d + l.length) % l.length].click(); };
      if (k === 'laps' || k === 'grid') q(`[data-step="${k}"][data-d="${d}"]`).click(); else if (k === 'wx') ring([...document.querySelectorAll('#rxWx button')]); else if (k === 'autogas' || k === 'assist') q(`[data-tog="${k}"]`).click(); else ring([...document.querySelectorAll(`.seg[data-key="${k}"] button`)]);
      setTimeout(renderRr, 0); }); }
  const t = TRACKS[S.track], tt = S.mode === 'tt', d = byCode(S.driver) || ALL[0], an = k => { const b = document.querySelector(`[data-tog="${k}"]`); return b && b.classList.contains('on') ? 'An' : 'Aus'; };
  const z = [tt || ['grid', 'Startplatz', 'P' + S.grid], ['laps', 'Runden', S.laps], ['wx', 'Wetter', WX_NAME[wxSel()]], tt || ['diff', 'Gegner', DIFF_NAME[S.diff] || 'Mittel'], ['line', 'Ideallinie', ({ off: 'Aus', brake: 'Bremsen', full: 'Voll' })[S.line] || 'Aus'], ['ctrl', 'Steuerung', S.ctrl === 'tilt' ? 'Neigen' : 'Touch'], ['autogas', 'Auto-Gas', an('autogas')], ['assist', 'Bremshilfe', an('assist')]].filter(x => x !== true);
  el.innerHTML = `<h1>${t.name}</h1><p>${tt ? 'Zeitfahren' : 'Rennen'}, ${t.km}. ${d.name}</p><div class="rrg">${z.map(([k, n, v]) => `<div class="rrz"><small>${n}</small><span><button data-r="${k}" data-d="-1" aria-label="${n} zurück">‹</button><b>${v}</b><button data-r="${k}" data-d="1" aria-label="${n} weiter">›</button></span></div>`).join('')}</div>`;
}
function renderMenu() {
  if (MENU.scr === 'race') setTimeout(renderRr, 0);
""")
open(f,'w',encoding='utf8',newline='').write(s)
