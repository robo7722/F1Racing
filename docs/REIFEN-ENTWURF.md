# Reifen: am Start glänzend, im Rennen rauer, ohne Streifen (27.12.2026, P24, in 3.14)

**Wunsch:** „Dazu sollen die Autoreifen am Anfang das Rennens glänzen und nur nach und nach rauer werden wie die jetzt sind. Bei rauer werden dürfen die keine streifen haben wir jetzt“, danach „Das raue sollte nur auf der Fahrfläche sein, nicht auf der Seite der Reifen“ und „Keine Bilder, wenn das korrigiert ist hochladen. Der reifen bleibt an der Seite glänzend“.

**Ursache der Streifen:** Beide Hälften von `textures/gummi.jpg` waren Rillenreihen, dazu legte `gummi()` Bänder rundum auf die Lauffläche.

**Jetzt:**
- Richtungsloses Korn aus `tools/textur/gummi_korn.py`
- Lauffläche: Verschleiß 0 (glänzend) bis 1 (matt, körnig) über die Renndistanz des Spielers
- Flanke samt Schrift: immer glänzend, ohne Korn
- Geprüft: Spielberg lädt ohne Fehler, Shader übersetzt. Nach dem letzten Umbau auf Wunsch ohne Bildprüfung; Abnahme im Spiel.

## Glanz schon nach den ersten Kurven weg (3.16, 27.12.2026)

**Wunsch:** „Die Reifen sollen ihren Glanz in den ersten 2 Rinden verlieren. Dann den Texturen Wechsel (Verschleiß) gleichlassen“, sofort berichtigt auf „2-3 Kurven“.

- Glanz (`GUMMI.g`): Rauheit der Lauffläche läuft vom Start bis zum Ausgang der dritten Kurve von 0,20 auf 0,95 und bleibt dann matt.
- `gummiGlanzWeg()`: Kurve = Richtungsänderung ab rund 20 Grad. Spielberg 2126 m, Spa 2324 m, Monza 1850 m, Monaco 958 m, Madrid 360 m.
- Farbe und Körnung (`GUMMI.w`, Verschleiß über die Renndistanz) unverändert; Flanke bleibt glänzend.

## Dreiecke und Kanten auf den eigenen Vorderreifen (3.21, 27.12.2026)

**Wunsch:** „Die Reifen haben noch dreiecke und Kanten, korrigiere das“, „Ich meine meine eigenen Vorderreifen aus der Cockpit Ansicht“, „Ich weiß nicht ob Geometrie oder Texturen das Problem sind“.

**Gemessen, es war beides:**
- Textur: Der Sägezahn-Aufdruck der innenliegenden Flanke zerfiel vom Sitz aus, fast von der Kante gesehen, in gelbe Dreiecke.
- Form: Die Modellreifen hatten nah 53 bis 76 Ecken rundum (Kanten bis 11 Grad), mittel 13 bis 21, fern 2 bis 4.

**Jetzt:**
- `reifenGlatt()`: Gummi als Drehkörper nach dem Querschnitt der nahen Modellstufe, 96 / 48 / 24 Teile rundum.
- Innenflanke nur noch ein glatter Farbring, außen Beschriftung wie bisher.
- Dreiecke je F1-Rad: 4600 / 1700 / 680 auf 9400 / 3200 / 1400. Wärme und Ruckler am Handy sind nicht gemessen.
- Geprüft: Cockpit in Spielberg vorher und nachher, alle drei Stufen F1 und F2, Regenmischungen ohne Fehler.
