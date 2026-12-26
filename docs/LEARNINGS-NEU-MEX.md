# Neue Learnings aus Mexiko (26.12.2026), zum Einsortieren in `LEARNINGS.md`

- **Streckenmeter verschieben sich durch die Glättung:** Die Linie im Spiel ist 4296,6 m lang statt 4305,1 m. Bauten nie nach Kartenmetern setzen, sondern in Weltkoordinaten oder mit einer Umrechnung (`sp(s)`).
- **`trackFree` scheitert hinter freien Zügen:** Es kennt nur die festen Wände. Abstand zur wirklichen Bande mit `hinter(x, z, d)` prüfen, und zwar jede Stütze und jede Wandecke einzeln, nicht nur die Mitte (Brückenstützen und Torwände standen vor der Bande).
- **Fußgängerbrücken am Luftbild lesen:** Ein Gittermuster über der Bahn ist ein Stahlfachwerk, keine Betonplatte. Rampen und Böschungen dort weglassen.
- **Kartenhäuser gesammelt über das Luftbild zeichnen,** bevor einzelne umgebaut werden: zeigt in einem Bild doppelte, abgerissene und falsche.
- **Kartenhäuser ohne Geschosszahl bekommen eine Zufallshöhe und Fensterläden:** Im Park standen dadurch alpine Wohnblöcke. Ohne Angabe niedrig halten (3 bis 7 m) und in der Stadt-Fassade `shutter` und `balcony` weglassen.
- **Wald aus einem 8-m-Raster des Luftbilds** traf die Lücken besser als Streuen; Bäume danach gegen Boxengasse und Tribünen sperren. Einzelne Büsche auf dem Asphalt der Boxengasse fielen erst beim Blick von innen auf.
- **Graue Naht zwischen Lack und weißer Linie:** Umrisse mit shapely bis an die Randlinie ziehen, nicht nur runden.
- **Kurz gemähter Rasen:** Büschel (`grassTufts`) für die Strecke abschalten, sonst sieht er ungepflegt aus.
- **Grüner Saum vor den Boxentoren:** Der Belag in `inPit` endete 20 bis 60 cm vor der Front, weil diese eine gerade Sehne ist und die Bande nicht. Belag bis unter die Front ziehen (hier 18,6 m) und mit waagerechten Strahlen nachmessen.
- **Zwei bündige Bleche (Schild auf Wand, Endkappe auf Dach)** meldet `klippf` als „flimmern“: 3 cm vorsetzen oder einlassen.
- **Fotomappe:** Ein Foto von einem anderen Standort lieber weglassen; ältere Fotos (2015, 2016) zeigen die Hallen östlich von Kurve 4 bis 6 noch nicht.
- **„Gäste“ in der Tribünenfront waren Büsche:** `klippf` meldete sie, ich hatte sie nach dem Farbeindruck als Zuschauer abgetan. Bei jeder Meldung das Netz bestimmen (Zahl der Eckpunkte, Instanzfarbe) und dann aus der Nähe ansehen.
- **Buschlage ist je Bau zufällig:** Ein sauberer Lauf beweist nichts. Alle Büsche rechnerisch gegen feste Bauten prüfen und Sperrbereiche in der `bu`-Schleife setzen.
- **`klippf` „steckt in“ bei Büschen neben hohen Wänden:** Gemessen wird 1,6 m über der Buschmitte, daher Fehlalarme (Stadion m 3967 bis 3999). Am Bild entscheiden.
