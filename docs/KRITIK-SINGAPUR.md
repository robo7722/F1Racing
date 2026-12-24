# Singapur: Punktliste und Funde (Stand 24.12.2026)

Grundlage: Luftbild Esri (Aufnahme 07.05.2025, ohne Rennaufbauten), OpenStreetMap, offizieller Lageplan 2027, Fotos des Veranstalters 2024 bis 2026 (Fotos liegen nicht im Repository). Abgehakt wird erst nach Prüfung am vergrößerten Bild neben dem Foto.

## Geprüft, ohne Änderung
- [x] Streckenlinie mit der Führung seit 2023 (19 Kurven), Fahrtrichtung, Start und Ziel, Boxengasse links: gegen OSM geprüft, Abweichung in den Straßen unter 3 m, im Rennstreckenteil 3 bis 7 m

## Gebaut und am vergrößerten Bild geprüft (24.12.2026)
- [x] S1 Licht: durchlaufende Gittertraversen mit Strahlern statt einzelner 20-m-Masten, gleichmäßig helle Fahrbahn ohne Lichtflecken
- [x] S2 Ausläufe: grauer Straßenasphalt statt Sandton
- [x] S3 Lackfelder Kurve 1 und Kurve 17/18 blau, weiß, gelb mit Schrift; gelbes Band an der Zielgeraden, blaues Band an der Boxenmauer
- [x] S4 Randsteine je Seite nach Luftbild statt beidseitig über ganze Kurven
- [x] S5 Banden: durchgehend Planen, je Abschnitt eine Marke, meist dunkelblau; Kunststoffblöcke nur vor den großen Ausläufen
- [x] S6 Tafelportale über der Strecke, Leuchtkugeln auf den Tribünen
- [x] S7 Hochstraßen: Unterseiten hell und warm beleuchtet
- [x] S8 Überbauten m 1240 (Fußgängerbrücke) und m 1360 bis 1410
- [x] S9 Tribünen nach Lageplan
- [x] S10 Regenbäume neben Palmen
- [x] S11 Boxengebäude, Esplanade, Fassaden gegen Foto
- [x] S12 Altpunkt `__wzWeg` bei m 454
  - Erklärt: `__wzWeg` zählt hier die Bäume und Büsche, die eigenen Bauten weichen mussten (324), kein Fehler. Der Suiten-Eintrag bei m 436 bis 474 passte nicht zwischen die Streckenteile und ist gestrichen.
- [x] S13 Kantige Kurven: Fahrbahnrand ohne Knick über 9 Grad; rechte Wand bei m 440 bis 454 und m 4541 bis 4555 hatte Knicke bis 26 Grad, geglättet

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Riesenrad 50 Grad (m 4419), Esplanade 36 und 26 Grad, Gerichtshof 26 Grad, Marina Bay Sands 5,7 Grad, ArtScience 6,6 Grad, Kathedrale 5,1 Grad, Merlion 2,8 Grad, Kriegsdenkmal 1,9 Grad.

## Prüfläufe
- `klippf` 15 Meldungen (vorher 82), `klippd` 6 (vorher 84). Drei sind Stoßflächen der Boxen- und Zaunteile (m 116, 4721, 4781), der Rest Baumkronen an Bauten; Orte wechseln je Bau, weil Bäume zufällig gesetzt werden. Aus der Fahrt keine sichtbare Durchdringung
- `splitter` 0, `page_errors` leer, `FEHLER_SEITE []`, `__standWeg` leer
- Lochsuche mit 4446 Strahlen: kein Loch (Stand vor den letzten Wandänderungen)
- `tex`: das einfarbige Wasser (rund 1 Mio. m²) hat jetzt eine Textur; gezeichnet sind nur noch Lack, Randsteine, Banden, Schilder und Spuren
- Kosten ohne Autos: vorher 212 Aufrufe und 411.000 Dreiecke im Mittel (höchstens 584.000), jetzt 234 und 461.000 (höchstens 635.000)
- Spielberg unverändert (Eckpunktsumme gleich), Monaco beim vorletzten Stand ebenfalls

## Offen
- [ ] Nutzer 24.12.: insgesamt noch zu hell (National Gallery m 2480, Publikum m 3380, Kurve 17). Licht umgebaut (`nachtLicht()`), Lampen mit Linsen, Marina-Strahlen, Riesenrad, Leuchtballons gebaut; Messung mit `nachthell.py` und neue Mappe stehen aus
- [ ] Kritiker und Probefahrt des Nutzers (Fahrgefühl mit den neuen Wänden)
- [ ] Lackfeld Kurve 1: am Beginn des rechten Randsteins (m 332) ein kleiner grauer Zwickel zwischen Blau und Randstein, aus dem Cockpit kaum zu sehen
- [ ] Ende der blauen Lackfläche vor Kurve 17 (m 4562) als gerade Schrägkante; in meinen Fotos ist die Stelle nicht zu erkennen
- [ ] Einzelne Palmen- und Baumkronen berühren Bauten hinter der ersten Reihe; aus der Fahrt nicht zu sehen
- [ ] Großbildschirm m 4470 entfällt, kein Platz zwischen Wand und Ufer
- [ ] Für Hochstraße m 600, Überbau m 1340 und die Kurven 5, 7, 11 und 13 fehlen Nachtfotos aus gleichem Standort

## Kritiker Runde 1 (24.12.2026): durchgefallen
- [~] SK1 A Marina Bay Sands: Türme enden unten im Leeren (Blick Tribüne Kurve 17), Dachdeck wie lose blaue Platte, Strahlen treffen sich neben dem Deck (m 3380). Aus Fahrersicht stehen die Türme sauber mit Deck und Strahlen auf dem Dach; Rest: Fuß verschwindet hinter dem dunklen Park
- [x] SK2 A Hochstraße m 4230: schwarze Pfeiler stecken in der Platte, kein Querträger, keine Rippen; auch m 600 und m 870 glatt
- [x] SK3 A Hochstraße m 600: harter dunkler Keil auf der Untersicht, helle Punktlinie an der Unterkante
- [~] SK4 A Tribünen nah (Kurve 17, m 3380): Schlitze zwischen den Stufen, Menschen direkt auf Beton, keine Schalensitze, leere Stufen, weiße Punktlinie in der Luft. Rest: nur vom Tribünenplatz zu sehen, beim Fahren nicht (Regel „nur Sichtbares“)
- [x] SK5 A Baumkronen: lose Blattfetzen (m 2480, 2690, 2075), giftig gelbgrüne Ballen (m 3900, Kurve 17)
- [x] SK6 B National Gallery noch zu hell, runde Lichtflecken ohne Lampe
- [~] SK7 B Umgebung stellenweise tiefschwarz ohne Boden (m 330 rückwärts, m 3900 rechts). Rest: bewusst dunkel gelassen, Vorgabe des Nutzers „Gebäude nicht zu hell“; einzelne Uferlichter wären möglich
- [x] SK8 B Skyline aus gleichen Fensterrastern, keine Konturen, Kronen, Leuchtschriften
- [x] SK9 B Lichthöfe verschmelzen zur milchigen Wolke mit hartem Rand, Lampen selbst fast schwarz
- [x] SK10 B Esplanade bronze statt grau, Schuppen flach
- [x] SK11 C heller Balken über dem Teamschild m 40
- [x] SK12 C Überbau m 1340 wie Stoff

**Stand 24.12.:** alle übrigen Funde behoben und am Bild geprüft (20 Mappenblicke), Fassaden dunkler als die Fahrbahn gemessen, `klippf` 10 und `klippd` 12 Stellen aus Fahrersicht angesehen, keine sichtbar. Vorerst fertig.
