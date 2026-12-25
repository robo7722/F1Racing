# Neue Lehren aus dem Umbau von Austin (25.12.2026)

- **Bemalung fehlt still:** `node --check` meldet eine Variable nicht, die nur in einer anderen Funktion deklariert ist; der Fehler verschwand im `try` und die ganze Bemalung war weg. Nach jedem Neubau die Fehlerzähler abfragen (`__cotaLackF`, `__cotaBauF` müssen leer sein, `__cotaLack` ungefähr gleich groß).
- **Rot wirkt flach gesehen rosa:** `lam()` legt über jedes Material mit `map === TEX.runoff` einen Himmelsglanz (`sheenMat`). Für Lack `TEX.runoff.clone()` nehmen.
- **Klipp-Prüfung nimmt je Netz nur 60 Stichproben:** Bei großen zusammengefassten Netzen fallen Funde durch. Mit 1500 Stichproben kamen 108 statt 4 Stellen heraus, nach dem Beheben 17.
- **`DoubleSide`-Werkstoffe melden bündige Rückseiten als Flimmern:** Bauteil 5 cm in den Nachbarn hineinführen.
- **Höhenraster USGS 3DEP über `exportImage` in EPSG:4326 ist verzerrt,** weil Länge und Breite nicht gleich viele Meter haben. EPSG:3857 abfragen und umrechnen (`mia_3dep.py` daraufhin prüfen).
- **Lackbänder mit Sternen:** im Streckenrahmen (Meter, Querlage) als Klassenbild einlesen, Sterne ausmaskieren, längs mitteln, Lücken mit größerer Glättung füllen; Sterne danach als eigene Liste setzen.
- **Flaggen und gerade Streifen nie aus der Farberkennung übernehmen:** Reifenspuren reißen Buchten und weiße Splitter hinein. Eckpunkte am Luftbild ablesen und als Vielecke bauen (Texas-Flagge Kurve 12).
- **Farberkennung hält Brückenschatten für dunkelblauen Lack und Betonwege für weißen Lack.** Alles unter Brücken von Hand prüfen.
- **Wiesenfarbe ändert sich trotz `groundTint` kaum:** `groundVar` mischt bei `dryGrass` zu 85 % einen festen Strohton hinein; dort je Strecke ändern und den `customProgramCacheKey` mit ändern.
- **`trackAt` gibt es beim Laden der Bodenkarte noch nicht:** Weltkoordinaten vorab ausrechnen.
- **Gedrehtes Bauteil über der Fahrbahn (m 3690):** Ein Festzelt mit falschem Drehsinn ragte über die Bahn, kein Prüflauf meldete es, erst der Rundgang. Nach jedem Bau mit Drehwinkel die Draufsicht neben das Luftbild legen.
- **Kartenrechtecke am Foto benennen:** „Halle an der Bühne“ war ein weißes Festzelt.
- **Spitzkehre mit breiter Außenseite (Kurve 12, 22 m statt 15 m):** Der gemeinsame Streifen ist links und rechts gleich breit. Außen einen eigenen Bogen aus Luftbildpunkten (Belag, weiße Linie, Farbband), innen `HW` unter den Kurvenradius senken, sonst faltet sich der Randstein.
- **Doppelte Tafelschrift („TEXAAERIS“):** Der freie Bandenzug begann rund 10 m vor dem geöffneten Bereich der festen Bande. Anfang des offenen Bereichs auf den Anfang des Zugs legen.
- **Lange Gebäuderückseiten** (Boxen vom Fahrerlager aus) sind von mehreren Streckenteilen zu sehen; vor dem Bau mit `sicht.js` prüfen, nicht nur die Front gestalten.
- **Weiße Splitter mitten in farbigen Lackfeldern:** kein Fehler der Triangulierung. Die Lagen lagen 5 mm auseinander, das Netz durfte aber 10 mm vom Gelände abweichen, also stach die untere Farbe durch. Lagenabstand (jetzt 7 mm) muss größer sein als `TOL` in `yasNetz` (Austin 6 mm), dazu die untere Farbe unter der oberen ausschneiden.
- **Ausgefranste Enden an Lackfeldern** sieht man nur in der Draufsicht: alle Felder als Kachelblatt zeichnen, bevor gebaut wird, und die Enden von Hand mit geraden Kanten schließen.
