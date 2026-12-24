# Neue Learnings aus Singapur (24.12.2026, zum Übernehmen in LEARNINGS.md)

- **Nachtstrecke, Licht:** Selbst leuchten in `wzABau` nur Fenster-, Fassaden-, `licht`- und `glas`-Lagen über `lit`. Matte Flächen (Beton, Putz, Bewuchs), die angestrahlt werden, brauchen `B.flut(stärke, Auslaufhöhe)` und danach `B.flut(0)`; `lit` auf Beton tut still nichts.
- **Schwarzer Nachthimmel statt Blaustich:** `TH.abend = [1, .9]` und `clouds[0] = 0`.
- **Banden nachts zu dunkel:** schwaches `emissiveMap` (.16) mit derselben Textur, sie stehen in echt im Flutlicht. Nicht die Farbe aufhellen.
- **Traversen über der Strecke statt Einzelmasten:** `raeum` dort nicht rufen, sonst verschwinden Bäume auf 20 m.
- **Baumkronen schwarz trotz Licht:** Bei Laubkarten mit `DoubleSide` dreht three.js die Normale nach der Blickseite. In `normal_fragment_begin` `faceDirection` auf 1.0 setzen (Muster `regenbaeume`).
- **Tropische Regenbäume:** Standorte am abgerollten Luftbild je Seite ablesen (`SGP_BAUM`), Kronenradius aus dem Abstand zur Bande; flacher Schirm auf kurzem Stamm, keine Kugeln.
- **Lack- und Farbstreifen:** `uFixed` und `uGenau` in `hStrip` nie zusammen setzen.
- **Grauer Zackenring schwebt über einem Haus:** Gesimshöhe falsch gerechnet (Geschosshöhe versehentlich mal 5). Schwebende Ringe zuerst bei `B.gesims` und `B.band` suchen, Höhe gegen `y1` halten. Der Fehler steckte seit der Vorarbeit in allen Ziegelhäusern der Kartendaten.
- **Schachbrettfassade:** nie `glas` und Fensterfotos im selben `f` mischen; die Glasfelder wirken nachts wie helle Wandstücke.
- **`__wzWeg` nach `B.fertig()`** zählt entfernte Bäume und Büsche. Eine Zahl um 330 in Singapur ist kein Fehler.
- **`klippd.js` baut die Strecke nicht selbst neu,** Ergebnis steht erst nach mehreren Minuten im Protokoll; bei leerem Protokoll warten.
- **Tafeln vor Kästen:** Abstand mindestens 5 cm, 2 cm meldet `klippf` als Flimmern.
- **Fotoquelle:** Die Tribünen- und Hospitality-Seiten des Veranstalters zeigen fast jede Kurve bei Nacht; Lageplan des Veranstalters für Tribünen nehmen, denn das Luftbild (Mai) zeigt keine Rennaufbauten.
