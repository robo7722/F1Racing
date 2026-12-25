# Neue Lehren aus Abu Dhabi (24. und 25.12.2026)

Zum Übernehmen in `docs/LEARNINGS.md`.

- **„Ebene“ Strecke vor dem Bauen gegen echte Höhen halten:** Abu Dhabi galt als `FLAT`. Die Höhen aus den Positionsdaten (OpenF1) zeigen an Kurve 2 bis 4 eine Kuppe von rund 10 m. Satellitenhöhenmodelle helfen dort nicht, sie enthalten Bauten.
- **Nach dem Einschalten von Höhen (`ELEV`) auf einer bisher ebenen Strecke:** Alle gemalten Flächen mit fester Höhe verschwinden unter der Kuppe (Zeichnungen, Schriften, Betonkanten). Sie brauchen ein Raster von 2,5 m auf `surfH`. Außerdem baut das Spiel dann den Grasstreifen `gfm`, der über Lackflächen liegt.
- **Dunkle Dreiecke auf der Fahrbahn:** Auslauffläche und Fahrbahn lagen auf gleicher Höhe. Auslauf 8 mm bis 28 mm darunter, dazu `polygonOffset` 1.
- **Klötze am Horizont:** Die gezeichnete Horizontlinie ergab bei grober Stützweite rotbraune Kästen. Fein stützen (3000 Punkte), Bauten gestuft, Wipfel unregelmäßig, kleine Fensterlichter.
- **Weiße Wände nachts:** Die Flächen am Hotel waren heller als die Fahrbahn. Weiß (f1f1ee) erscheint im Flutlicht mit 164 bis 182, bei 0xbcbcb8 liegt es deutlich darunter; mit `nachthell.py` nachmessen.
- **`nachthell.py` bei Dämmerung:** Der Himmel ist dort in echt heller als die Bahn und wird rot markiert; nur Bauten und Boden werten.
- **`klippf` und `klippd` melden am Hotel 266 Mal „flimmern“ (m 4450): Fehlalarm.** Geschossbänder und geschlossene Fassade (`wandfeld`) liegen in einer Ebene und im selben Material, `ohneBruecke` zeichnet je Stelle nur eines davon. Vor einer Änderung erst nachsehen, ob beide Flächen dort überhaupt gezeichnet werden; ein Versatz von 3 cm an der falschen Stelle änderte nichts und wurde zurückgenommen.
- **Freier Zug statt Wandtabelle an spitzen Auslaufecken:** Wo der Auslauf im Luftbild eine Ecke hat, macht `WR` je Streckenpunkt eine gezackte Bande. Bereich in `YAS_OFFEN` öffnen und die Bande als `YAS_ZUG` mit Koordinaten führen.
- **Kartenhäuser ohne Gegenstück im Luftbild** (`umfeld.json`): in Abu Dhabi mehrere; vor dem Bauen löschen, echte Bauten mit eigener Liste setzen.
- **Fotos aus Zuschauersicht je Block** (gpdestinations.com, Tribünenseiten) zeigen fast jede Kurve des Kurses; Zustand und Aufnahmejahr prüfen.
- **Skripte für `dauer.sh js`:** Spielvariablen sind nur in `window.__stkEval('…')` sichtbar, sonst ReferenceError.
- **Feines Bodenraster verdoppelt die Dreiecke:** Ein Raster mit fester Kantenlänge über alle großen Flächen kostete 430.000 Dreiecke. Jetzt wird eine Kante nur geteilt, wenn die Gerade mehr als 3 mm vom Gelände abweicht; der Rest bleibt grob. Entscheidung immer je Kante treffen, dann gibt es keine Risse zum Nachbarn. Nach jedem Netzumbau Dreiecke je Werkstoff zählen, nicht erst am Ende.
- **Lochsuche trifft die Wandlinie:** Strahlen genau auf der Bande melden Löcher, die keine sind; die Stelle aus Fahrersicht ansehen.
