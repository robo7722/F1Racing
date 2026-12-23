# Monza und Hungaroring: Vermessung, Fotofunde, Stand (23.12.2026, abgebrochen auf Wunsch)

Noch kein Kritikerlauf. Fotos mit Quellen: `tools/vorlagen/monza`, `tools/vorlagen/hun` (je `quellen.txt`, Wikimedia Commons). Luftbild: `tools/gelaende/luftbild.py`. `tools/gelaende/kies.py <hun|monza> <halbe Breite>` schätzt je Streckenmeter Kies/Asphalt/Gras neben der Bahn; braucht vorher `ROH=<Scratchpad>/wzE_lb_<strecke>.png` aus luftbild.py. Dürre Erde meldet es fälschlich als Kies, Ergebnis immer am Luftbild prüfen.

## Monza
**Gebaut, ein Kameralauf ohne Seitenfehler, danach nur Ungarn-Reste entfernt (Syntax geprüft, nicht erneut gestartet):**
- Randsteine rot-weiß-grün mit kürzeren Feldern, grüner Farbstreifen dahinter (Fotos 2018/2019).
- Zwei Zeitnahmetürme links der Zielgeraden, Luftbild (-462, 795) und (-404, 216).
- Kies nur noch in diesen Abschnitten (Streckenmeter): links 1000–1560, 1870–1960, 2180–2440, 2510–2690, 3740–3870, 4800–5250; rechts 590–780, 3630–3890.
- Grasstreifen bis an die Linie: im Bild an der Zielgeraden NICHT zu sehen, dort liegt weiter grauer Asphalt.

**Offen:**
- Gras neben der Zielgeraden (Fotos `gerade_2022`, `zielgerade_turm`: Gras beginnt direkt an der weißen Linie). Vermutete Ursachen, nicht geprüft: Start/Ziel hat dieselbe Kennung `NOWALL === 3` wie die Schikane und ist im Grasstreifen ausgenommen; oder `lam()` reicht bei `TEX.grassP` die Bodenkarte `FLA` weiter, die dort Asphalt malt. Mit `tools/pruefen/schicht.js` klären, sonst `BODEN_KORR.monza`.
- Erste Schikane: ringsum Asphalt; im Luftbild liegt nach der Ausfahrt rechts Kies (x -335 bis -300, z -250 bis -110), dazwischen Gras und grüne Farbe.
- Große Tribüne links vor der Schikane (Luftbild x -400 bis -380, z -290 bis -135) fehlt: der Code lässt im Umkreis von 230 m um die Schikane keine Tribünen zu.
- Alte Steilkurve neben der Schikane war in den Ansichten 106 und 128 nicht zu sehen (Foto `schikane_steilkurve`, `steilkurve_2023`); Lage im Luftbild von (-370, 60) über (-300, -110) nach (0, -250).
- Laserdaten in `MONZA_REF` liegen auf der Zielgeraden 11 bis 16 m weiter südlich als das Luftbild (Türme: z 808 und 227 statt 792 und 216); betrifft auch die daraus gebauten Tribünen. Die Tribuna Centrale steht nach Luftbild.
- Podiumsscheibe über der Boxengasse: Luftbild (-433, 761), runder Bau am Südende (-411, 794); im Spiel prüfen.
- Baumstämme enden an mehreren Stellen sichtbar vor der Krone (Runde bei 1810 m und 2530 m rechts).
- Boxengasse vom Balkon (`p5_monza`) noch nicht verglichen: Kamera stand im Gebäude.

**Messwerte vor der Änderung** (Dreiecke, alle 1/8 Runde): 700460, 732278, 700508, 604344, 726367, 944469, 501206, 994975. Nach der Änderung nicht gemessen.

## Hungaroring
**Im Spiel nichts geändert.** Der Entwurf unten wurde nie ausgeführt.

**Funde (Luftbild, Umbau 2025):**
- Kies gibt es nur noch an zwei Stellen: Schikane (x 565–620, z -735 bis -655) und links vor der schnellen Linkskurve (x 700–770, z -270 bis -180). Das Spiel zeigt dagegen fast überall Kies. Sonst liegt außen heller Asphalt oder Beton, innen Wiese.
- Hinter den rot-weißen Randsteinen läuft ein dunkelgrüner Farbstreifen (Foto `randstein_2015`).
- Neben den Geraden Gras bis fast an die Linie; im Spiel graubrauner Saum.
- Reifenstapel und Schutzwände sind blau-weiß, im Spiel grün-rot.
- Brücken über die Strecke im Luftbild: (572, -618), (706, -20), (440, 80), (365, 115), (20, -147).
- Haupttribüne, Boxengebäude und Turm vorhanden und plausibel; noch nicht mit Fotos nach dem Umbau verglichen (nur Fotos bis 2022 gefunden).

**Messwerte** (Dreiecke, alle 1/8 Runde): 883814, 1005841, 826571, 796044, 1054672, 878010, 1484275, 936074. Der Wert bei 3/4 der Runde ist hoch, Ursache nicht untersucht.
Klipp-Prüfung: 97 Funde, darunter 3 Tribünen mit 1,8 bis 2,0 m hohem Sockel und einmal Boden 0,1 m in der Tribüne. Die Paare „8d9499 / ffffff“ sind Vorder- und Rückseite der Werbetafeln, also Fehlalarm (auf allen Strecken).

**Entwurf, ungetestet** (vor der Zeile `if (TRK === TRACKS.spa) … GRL[i] = GRR[i] = 0`; `RUNP` global anlegen und in `surfaceBau` als `runoff` melden):
```js
  RUNP = null; if (TRK === TRACKS.hun) { RUNP = [new Uint8Array(N), new Uint8Array(N)]; const kr = new Float32Array(N), n9 = Math.round(45 / DS); for (let i = 0; i < N; i++) { let m = 0; for (let k = -n9; k <= n9; k++) { const v = KS[(i + k + N) % N] * (1 - Math.abs(k) / (n9 + 4)); if (Math.abs(v) > Math.abs(m)) m = v; } kr[i] = m; }
    for (let i = 0; i < N; i++) for (const [sd, W, GR, R9] of [[-1, WL, GRL, RUNP[0]], [1, WR, GRR, RUNP[1]]]) { if (NOWALL[i] === 3) continue; const o = HW[i] + 8, x = PX[i] + RX[i] * o * sd, z = PZ[i] + RZ[i] * o * sd, kies = x > 556 && x < 645 && z > -745 && z < -648 || x > 690 && x < 782 && z > -280 && z < -165; const aus = kr[i] * sd < 0 && Math.abs(kr[i]) > 1 / 400; if (GR[i] && !kies) { GR[i] = 0; if (aus) R9[i] = 1; } else if (GR[i] && !aus) GR[i] = 0; } }   /* Luftbild 2025: nur noch zwei Kiesbetten, sonst außen heller Asphalt, innen Wiese */
```
Belag dazu, neben dem Grasstreifen von Monza:
```js
    if (RUNP) { const am = lam({ map: TEX.runoff, normalMap: TEX.runoffN, roughness: .85, color: new THREE.Color(1.5, 1.45, 1.36), ...po(-2) }), a = { conform: true, uScale: 12, vScale: 12 }; hStrip(i => HW[i], i => Math.max(HW[i] + 2, WR[i] - .3), .022, .022, am, { ...a, mask: i => RUNP[1][i] }); hStrip(i => -Math.max(HW[i] + 2, WL[i] - .3), i => -HW[i], .022, .022, am, { ...a, mask: i => RUNP[0][i] }); }
```
