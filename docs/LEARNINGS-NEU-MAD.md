# Neue Lehren aus Madrid (26.12.2026), zum Einsortieren in `LEARNINGS.md`

### Quellen
- **Höhenmodell Spanien:** Der Kartendienst des IGN liefert als TIFF gerundete oder leere Werte; als ASCII-Raster abfragen.
- **Erdarbeiten nach der Höhenmessung:** Das amtliche Modell zeigt das Gelände vor dem Bau. Unterschied zwischen gefahrener Höhe (OpenF1) und Modell je Streckenmeter zeichnen: zeigt Einschnitte, Dämme und Unterführungen sofort.
- **KI-Bilder und Entwürfe in Bildersammlungen neuer Strecken:** An falscher Schrift, unmöglichen Zäunen und fremden Bauten erkennen. Jedes Foto vor der Verwendung einem Streckenmeter zuordnen; gelingt das nicht, nicht verwenden.
- **Zustand vor dem Rennen ist nicht der Rennzustand:** Auf Rundgangsfotos fehlen Lackfelder und Planen, die zum Rennen da waren.
- **Sitzplan zeigt Tribünen, die nie aufgebaut wurden.** Das Rennfoto gilt.
- **Rundgangsfotos blicken oft gegen die Fahrtrichtung:** zuerst Seite von Randstein und Tafel prüfen, dann den Kamerastandort festlegen. Die gelbe Brücke war dadurch lange am falschen Meter gesucht.

### Mappe
- Mappenkamera früh anlegen und am Fotostandort bestimmen. Das Spiel wertet den Bildwinkel nicht aus; Spielbild stattdessen auf den Bildwinkel des Fotos zuschneiden (mittlere 66 Prozent).

### Boden, Lack, Banden
- **Neue Strecke mit gemessenem Boden** muss in der gemeinsamen Randsteinzeile stehen, sonst baut die Automatik eigene Randsteine daneben.
- **Dünne Lacklagen auf überhöhter Fläche stechen durcheinander:** Streifen eines Bands in eine Zeichnung legen, ein Netz statt drei (`bahnen` in `madLack`).
- **Asphaltzacken im Lack an einem Buckel:** `yasNetz` teilte Kanten unter 3,2 m nicht weiter. Für Madrid jetzt bis 1 m; auf anderen Strecken mit Buckeln (Austin, Mexiko) an denselben Zacken zu erkennen.
- **Freie Bande schwebt über einer Senke (bis 60 cm):** Die Höhe wird über 12 m geglättet. Für Madrid einmal statt dreimal, dazu ein Fuß in Bandenfarbe bis unter den Boden (`jedPlane`). `bandenstufe` und `bandenboden` hatten die Stelle nicht als Fehler gezeigt.
- **Hellblaue Oberkante an der freien Bande:** Der Ausschnitt der Tafelzeichnung war mit .117 höher als eine Zeile (1/9 = .111), die Nachbarzeile ragte herein. Bei neun Bandenfarben .104.
- **Tafel wird grau:** `rueckGrau` erkennt die Rückseite an der Laufrichtung der UV-Werte. Ergänzte Flächen brauchen dieselbe Richtung, nie gleiche UV-Werte an allen Ecken (weiße Punkte durch das Relief).
- **Angeschnittene Tafel am Zuganfang:** Beginn von `…_OFFEN` und Anfang des freien Zugs müssen auf 4 m genau zusammenfallen; danach jeden Übergang aus 10 m ansehen. Kein Prüflauf meldet das.
- **Wiesenstreifen des Nachbarteils überspannen Lack:** Büsche und Streifen auf Lackausläufen über `excl` sperren.

### Bauten
- **Tribünenbaustein `rang`** folgt dem Bogen der Bande; gerade Blöcke ließen Lücken.
- **Ein Haus kann in drei Quellen stehen** (`OSM_…`, `umfeld.json`, eigener Bau); beim Entfernen alle drei prüfen.
- **Doppelter Schlüssel in `WEG`** überschreibt den ersten still.
- **Glasfarbe bei `wzCGlas`** ändert sich nur über den Shader, nicht über die Werkstofffarbe.
- **Einseitige Wandzüge** zeigen nur ihre Innenseite: von der anderen Seite ansehen.

### Aus der Selbstprüfung (26.12.)
- **Gepunktete sandfarbene Linie unter festen Banden:** Die Erdschürze (`skirtM`) scheint zwischen Tafel und Belag durch. Die Tafel beginnt in Monaco, Monza und Madrid 7 cm tiefer. Betrifft vermutlich weitere Strecken, dort nicht geprüft.
- **Zeltdach wirkt aus Fahrersicht wie ein Gitter:** Das Fachwerk war im Foto unter der Plane gar nicht zu erkennen. Geschlossene graue Untersicht mit `unterLicht` und kräftige vordere Pfosten (`D.schlicht`, `D.pf`).
- **Dächer standen an den falschen Blöcken:** Die Rundgangsfotos waren gegen die Fahrtrichtung aufgenommen. Vor dem Bauen die Blickrichtung über Blocknummer, Farbband und Krümmung bestimmen.
- **Lackfeld mit Schrift als eine Zeichnung** (`feld(...)` samt `wort`), nicht als zwei Lagen; das Ende läuft an der weißen Linie spitz aus.
- **Asphalt wirkt neben dem Foto zu hell:** erst messen. Die Mittelwerte lagen im Spiel bei 59 bis 103, auf den Fotos bei 59 bis 144; der Eindruck kam vom Bildausschnitt.

### Prüfen
- **Hallentore und Lisenen melden bündige Rückseiten als „flimmern“:** Fehlalarm, trotzdem aus Fahrersicht ansehen.
- **Bild geöffnet, bevor es fertig war:** Unter gleichem Namen lag noch die alte Aufnahme. Zieldatei vor jeder Aufnahme löschen.
- **`boxendicht` meldet offene Lackausläufe als Loch:** waagerechte Messstrahlen vom Asphalt gegen die Bande zählen (15.510 Strahlen, 0 Lücken), danach Ein- und Ausfahrt ansehen.
- **Rundgang dauert länger als 15 Minuten:** Das Warten bricht ab, das Skript läuft weiter; nicht neu starten.
