# Neue Lehren aus Interlagos (24.12.2026), zum Übernehmen in LEARNINGS.md

- **Brasilien, São Paulo:** GeoSampa (WMS/WFS der Stadt) liefert Orthofoto, Höhenpunkte, Bäume und Gebäude mit Höhe. Große Ebenen mit `CQL_FILTER` auf Umkreis und Höhe einschränken; so kamen 332 echte Hochhäuser für die Skyline zusammen.
- **Höhenprofil immer gegen das Höhenmodell legen:** Interlagos lag bis 10,6 m daneben. Danach sitzt alles andere von selbst besser.
- **`RAND` greift nur bei `runoffKind: 'gravel'`,** auch wenn es keinen Kies gibt; Kies dann über die Tabelle auf null setzen.
- **Breite Randsteine:** Breite je Streckenpunkt in `KBR` statt fester 1,5 m.
- **Reifenschleife im Montréal-Zweig setzt die Höhe 0:** auf Strecken mit Gefälle nicht übernehmen.
- **Fotoplanen überschreiben die Bandenfarbe:** erst nachsehen, welche Schicht vorn liegt.
- **Höhenraster verschmiert Stützmauern:** ebene Fläche vorgeben, `feinBoden` dazu, das Raster darunter absenken.
- **„… is not a function“ beim Prüfen:** Der Aufbau wurde vorher abgebrochen. Ohne `--bleib` laufen lassen, dann steht die wirkliche Meldung da.
- **Zwei nahe Streckenteile:** Ihre Wiesenstreifen überlagern sich, Lack- und Asphaltflächen sinken darunter. Fläche an den Dreiecken darüber ausrichten, Normalen dabei nicht neu rechnen (sonst Facetten), Bodenschrift auf den höchsten Wert legen. Das Bodenraster unter den Streifen absenken.
- **Lochsuche von oben:** Strahlen im Raster nach unten; kein Treffer = Loch. Eine „Tribüne im Hang“ und helle Dreiecke waren in Wahrheit ein Loch im Boden.
- **Braune Hügel in grüner Gegend:** `LAND_ART` 3 ist trockenes Buschland; 0 nehmen und die Strecke in `FERN_WALD` eintragen.
- **Stadtboden-Kacheln nur dort, wo Häuser stehen,** sonst liegt eine graue Platte am See.
- **Auffälliges erst am Foto prüfen, dann entfernen:** Gittermast und eckiges grünes Lackfeld sahen falsch aus und sind echt.
- **Büsche unter Tribünen:** beide Quellen sperren, `bu` hinter den Banden und `zuBau` im Unterholz neben den Bäumen (Muster Shanghai, Interlagos).
- **Vor dem Vergleich nach einem Merge die Commit-Nummer festhalten:** `origin/grafik-modelle` war inzwischen weitergewandert, eine „verlorene“ Zeile war nur neuer.
- **Merge-Konflikte, bei denen beide Seiten nur eine Strecke ergänzen,** lassen sich wortweise zusammenführen; danach zählen, wie oft `TRACKS.<strecke>` vorher und nachher vorkommt.
