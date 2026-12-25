# Neue Learnings aus Miami (25.12.2026), zum Übernehmen in LEARNINGS.md

- **Bauteile gegen die wirkliche Absperrung prüfen, nicht gegen `WL`/`WR`:** Wo die Bande als freier Zug (`ZWALL`) hinter einem breiten Auslauf steht, lagen Brückenfüße, Kameraturm und Kommandostände auf der befahrbaren Seite. `tools/pruefen/innen_bande.js` flutet von der Fahrbahn aus und listet alles, was innen steht.
- **`boxendicht.js` meldet bei offenen Ausläufen Fehlalarme:** dort `tools/pruefen/boxen_flutung.js` nehmen, danach Ein- und Ausfahrt ansehen.
- **Lackfelder aus dem Luftbild** enden selten genau an der Fahrbahn: Punkte nahe am Rand auf die Fahrbahnkante schieben (`anRand` in `miaLack`), sonst liegt Türkis über der weißen Linie oder es bleibt ein grauer Streifen.
- **Gras auf eigenen Asphaltflächen:** Der gemeinsame Wiesenstreifen lag stellenweise höher. Eckpunkte innerhalb der Fläche um 25 cm senken. `userData.part` wird erst später gesetzt und taugt beim Bauen nicht als Kennzeichen. Suche: `gras_im_auslauf.js` (vorher 69 Treffer, danach 1).
- **Schwarzblauer Asphalt unter breiten Hochstraßen:** eingebackener Schatten ohne Streulicht. `bakeMin` im `BAKE`-Baustein hebt ihn je Strecke an (Miami .8, sonst 0).
- **Bläulicher Beton am Tag:** Farbe der Hemisphäre und `look.sh`/`lift` neutral stellen, nicht den Beton umfärben.
- **Felder zwischen Schildern** an einem Gebäude in der Farbe der Schilder halten, sonst wirken sie wie fehlende Tafeln.
- **Metall ohne passende Textur wird fast schwarz** (Tennistribüne): Trapezblech mit eigener Farbe statt des dunklen Brückenwerkstoffs.
- **Holzhaus nach Foto statt aus dem Klub-Baustein:** Ein gemeinsamer Baustein für alle Terrassenhäuser traf Farbe, Pfosten und Dach des Hauses an der Ziellinie nicht. Fotos vor dem Kritiker noch einmal Bau für Bau daneben legen.
- **Lackfarbe an mehreren Rennfotos messen, nicht am Luftbild:** Das Türkis war nach dem Luftbild deutlich zu matt. Dazu das Aufnahmejahr beachten, Kurve 1 war 2026 blau statt dunkel.
- **Lackband entlang einer engen Kurve:** Zwischen den 2-m-Punkten auf einem Bogen verfeinern (`rund` in `miaLack`), Außenkante mit dem Abstand zur wirklichen Bande begrenzen (auch `ZWALL`), sonst liegt Farbe hinter der Bande auf der Wiese.
- **`klippall` schaltet alle Netze sichtbar:** Leistung erst nach einem Neuladen messen (442 statt 260 Aufrufe).
- **Prüfbilder mit gleicher Nummer, aber neuem Namen** bleiben neben den alten liegen; vor dem Paarblatt löschen.
