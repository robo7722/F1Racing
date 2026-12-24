# Neue Lehren aus dem Umbau von Melbourne (24.12.2026)

Zum Einarbeiten in `LEARNINGS.md`.

- **Bauwerke über breiten Ausläufen:** Fußpunkte von Brücken und Zelten gegen `WL`/`WR` am selben Meter prüfen. Eine feste Zahl aus dem Foto stand in Melbourne vor der Bande im Kies (Brücke m 4525, Zelt m 395). `trackFree` meldet das nicht, `klippf` auch nicht.
- **Werbebanden mit wechselnder Marke:** `vStrip` hat jetzt `opt.zeile(i)`; die Marke wechselt nur an Tafelgrenzen, sonst wird Schrift angeschnitten. Gilt auch, wenn die Maske rundum gesetzt ist.
- **Schwarze oder gespiegelte Tafeln in `wzCBau` (u rechts, v Fahrtrichtung):** Reihenfolge `[u0,y0],[u1,y0],[u1,y1],[u0,y1]` für die Seite, die man in Fahrtrichtung sieht.
- **Zwei Kästen übereinander nie bündig:** 3 bis 5 cm überlappen lassen und an den Stirnseiten einige Zentimeter zurücksetzen, sonst bleibt dort ein flimmernder Streifen.
- **Grüne Baumstämme:** kommen von der Instanzfarbe (Farbton .26 bis .42), nicht von der Stammtextur. Für Eukalypten Tönung fast neutral halten.
- **Dreiecke vorher und nachher nur mit derselben Messung vergleichen:** Die 22 Autos machen im Mittel rund 240.000 bis 320.000 Dreiecke aus und kommen je nach Ferndarstellung verschieden dazu; derselbe Stand ergab einmal 567.000, einmal 627.000. Deshalb zusätzlich ohne Autos messen und den alten Stand noch einmal laufen lassen.
- **Prüfsumme der ausgelieferten Seite** weicht immer von der Datei ab (der Prüfserver ergänzt etwas). Stattdessen nach einem neuen Textstück suchen.
- **`splitter.js` in einer offenen Strecke** braucht sehr lange (über zwei Minuten): im Hintergrund starten.
- **Umfeld ohne Gebäudeliste:** `umfeld.json` hatte für Melbourne keinen Eintrag; Häuser aus OpenStreetMap im Umkreis von 230 m reichen für die Sicht beim Fahren.
