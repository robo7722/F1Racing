f='neu/index.html'; s=open(f,encoding='utf8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep("function loading(on) { if (on) {","function loading(on) { if (on) { ladeBild();")
rep("function loading(on) {","""// Streckenladebildschirm: Foto der Strecke, unten Fahrer und Startplatz, groß der Streckenname (ohne Strecke bleibt das Startbild)
function ladeBild() {
  const L = $('#loading'), t = typeof TRACKS !== 'undefined' && TRACKS[S.track]; L.classList.toggle('bild', !!t); if (!t) return;
  const d = byCode(S.driver) || ALL[0], art = S.mode === 'tt' || MENU.mode === 'tt' ? 'Zeitrennen' : typeof QL !== 'undefined' && QL ? 'Qualifying' : '';
  let z = $('#ldSatz'); if (!z) { z = document.createElement('div'); z.id = 'ldSatz'; $('#ldTrk').before(z); }
  z.innerHTML = (art ? `<span>${art}</span>, ` : '') + `<span>${TEAMS[d.team].name}</span>, <span>${d.name}</span>` + (art ? '' : `, <span>Startplatz ${S.grid}</span>`);
  let l = $('#ldLand'); if (!l) { l = document.createElement('div'); l.id = 'ldLand'; $('#ldTrk').after(l); }
  l.textContent = t.land || '';
  L.style.setProperty('--foto', `url("textures/menue/st_${S.track}.webp")`);
}
function loading(on) {""")
rep("$('#ldTrk').textContent = t ? t.name + (t.land ? ' · ' + t.land : '') : '';","$('#ldTrk').textContent = t ? t.name : '';")
rep('</style>\n<body','''/* Streckenladebildschirm */
#loading.bild { background: linear-gradient(0deg, #07080af2 0%, #07080ab0 30%, #07080a00 62%), var(--foto) center / cover no-repeat, #07080a !important; display: block !important; }
#loading.bild.hidden { display: none !important; }
#loading.bild::before, #loading.bild::after, #loading.bild .ldLogo { display: none !important; }
#loading.bild .ldBox { position: absolute; left: max(40px, env(safe-area-inset-left)); right: max(40px, env(safe-area-inset-right)); bottom: 22px; top: auto; width: auto !important; max-width: none !important; margin: 0; padding: 0; transform: none !important; display: grid; grid-template-columns: 300px 1fr; column-gap: 20px; align-items: center; text-align: left; background: none !important; border: 0 !important; box-shadow: none !important; animation: none !important; font-family: Arc, system-ui, sans-serif; color: #fff; }
#loading.bild .ldBox > * { grid-column: 1 / -1; margin: 0 !important; text-align: left !important; font-family: inherit !important; font-style: normal !important; text-transform: none !important; letter-spacing: 0 !important; }
#loading.bild #ldSatz { font-size: 17px; font-weight: 600; }
#loading.bild .ldTrk { font-size: clamp(34px, 15vh, 64px) !important; font-weight: 800 !important; font-stretch: 120% !important; letter-spacing: -.045em !important; line-height: 1.02; color: #fff !important; }
#loading.bild #ldLand { font-size: 16px; font-weight: 600; margin-bottom: 14px !important; }
#loading.bild .ldBar { grid-column: 1; width: 300px !important; height: 4px !important; border-radius: 2px; overflow: hidden; }
#loading.bild .ldTxt { grid-column: 2; font-size: 14px !important; color: #fff !important; opacity: .85; }
</style>
<body''')
open(f,'w',encoding='utf8',newline='').write(s)
