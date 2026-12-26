# Bahrain: Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri (Aufnahme 21.02.2025, 0,5 m je Bildpunkt), OpenStreetMap, Fahrhöhen aus den Positionsdaten von OpenF1, Fotos von den Tribünen und vom Rennwochenende (gpdestinations.com, oversteer48.com und weitere). Fotos liegen nicht im Repository. Ursprung 26,031766 N, 50,510539 O. Die Blicke der Mappe stehen in `tools/pruefen/mappen/bhr.js`.

## Gebaut und am vergrößerten Bild geprüft
- [x] B1 Streckenlinie nach Karte, Luftbild und gefahrener Linie; Länge 5390 m (echt 5412 m), Fahrbahnbreite 11,4 bis 22 m. Start, Fahrtrichtung und Boxenseite (rechts) stimmen
- [x] B2 Höhen gemessen, Unterschied 16,6 m, Boden auch zwischen den Streckenteilen stetig
- [x] B3 Banden je Seite gemessen, an den offenen Ausläufen freie Leitplanken nach Luftbild
- [x] B4 Boxengasse an Ein- und Ausfahrt geschlossen
- [x] B5 Randsteine, Ausläufe, Lackflächen (Türkis, Blau, Rot), heller Belag, Boxenmauer und Startaufstellung nach Luftbild; Rasen nur dort, wo es ihn gibt, sonst Wüstenboden mit 601 Sträuchern aus dem Luftbild
- [x] B6 Haupttribüne und Batelco-Tribüne: Segeldach mit Fachwerk, Gitter-Windtürme violett, Logen, Stirnseiten mit Treppen
- [x] B7 Tribünen Kurve 1, University und Victory: offenes Stahlgerüst, flaches Blechdach mit Verlauf an der Unterseite, Masten mit Abspannungen, Einzelpersonen
- [x] B8 Boxengebäude mit gelbem Band, Zeltdächern und Türmen, Kommandostände, Startbrücke
- [x] B9 Sakhir-Turm: kräftigere Balkonringe mit Lamellen, blaue Lichtkanten, Zeltkrone, wehende Fahne
- [x] B10 Nachtlicht: Strahler als Körper mit Linsen, Fahrbahn neutral, Himmel ohne Lichtscheibe
- [x] B11 Kurve 10: Splitter, Höhenstufe und Sandkerben am Randstein behoben

## Alte Funde
- [x] Banden und Mauern der Schattenseite sehr dunkel · [x] Leuchtkörper flach · [x] Wüstenboden · [x] Stirnseite der Haupttribüne · [x] Balkonringe des Turms zu dünn · [-] geparkte Autos nicht gebaut (Regel: keine Parkplätze hinter den Banden) · [x] Verlauf der Dachunterseite
- [x] Weiße Tribünendächer zu hell (Kurve 1, University, Victory): Es lag ein zweites, falsches Zeltdach über dem richtigen; entfernt
- [~] Dach der Haupttribüne goldgelb hell: in echt ebenso angestrahlt (Nachtfotos), deshalb nur gedämpft

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Haupttribüne 67 Grad, Tribüne Kurve 1 67, Boxengebäude 66, Batelco-Tribüne 61, Victory 42 und 45, University 30 und 34, Sakhir-Turm 16 Grad. Alle Bauten sind also zu sehen.

## Prüfläufe
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen | angesehen, Funde behoben; nach dem Entfernen der falschen Dächer nur die betroffenen Stellen erneut |
| `boxendicht` | vorher 28 offene Stellen, jetzt 0; Ein- und Ausfahrt am Bild geprüft |
| `weiss` | Fahrbahn Rot gegen Grün −3,2, Blau gegen Grün +3,3, Helligkeit 127 (Endstand) |
| `nachthell` | Fahrbahn 113 bis 141. Heller sind nur Sand, Beton, weiße Linien, die angestrahlte Dachunterseite und die Sockelwand der Tribünen an der Strecke |
| `klippf` (Stand 7964bea, danach nur der Himmel geändert) | 24 Meldungen, mit allen Netzen sichtbar 28; je Art aus der Nähe angesehen, kein Flimmern zu sehen |
| `klippd` | 28 Meldungen, dieselben Stellen |
| `splitter` | 4 Meldungen (m 4950 und 5034): echte gemalte Querlinien |
| `ecken` (früherer Zwischenstand) | 379 Meldungen, fast alle an echter Bemalung; die stärksten sieben Stellen vergrößert angesehen, glatt |
| `dreiecke` | 5 Keile (84 bis 113 m entfernt), 460 Falten ab 67 m; aus der Fahrt keine zu sehen |
| Lochsuche (früherer Zwischenstand) | 10.743 Strahlen; Treffer nur 47 bis 72 m neben der Strecke, aus der Fahrt nicht zu sehen |
| `tex` | gezeichnet nur Lack, Glas, Lichter, Boxenschilder, Zielkaro |
| Ladefehler | `FEHLER_SEITE []`, `page_errors []`, `__wzWeg` und `__standWeg` leer |
| Andere Strecken | Spielberg: Eckpunktsumme unverändert (245 Netze, 11.324.171 Punkte), gemessen vor den letzten beiden Änderungen (Zeltdach nur Bahrain, Himmelsscheibe mit Vorgabe wie bisher); Abu Dhabi lädt ohne Fehler |
| Leistung mit 22 Autos | 275 auf 344 Zeichenaufrufe, 680.000 auf 719.000 Dreiecke im Mittel, höchstens 1.389.000 auf 1.131.000 |
| Leistung ohne Autos | 221 auf 306 Zeichenaufrufe, 455.000 auf 619.000 Dreiecke, höchstens 721.000 auf 932.000 |

## Offen
- [ ] Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft
- [x] (25.12.) Sitze der Haupttribüne sind im Foto einzelne blaue Schalen (wenige gelb und rot), im Spiel durchgehende Bänke; dadurch wirken die Ränge von den Plätzen aus stufiger
- [x] (25.12. blaue Leuchtringe) Sakhir-Turm: auf dem Nachtfoto leuchtet die ganze Fassade blau, im Spiel nur die Balkonkanten und einzelne Fenster
- [x] (25.12. gedämpft) Violettes Licht der Windtürme ist kräftiger als auf dem Foto
- [x] (25.12. gebaut) Großbildschirme über dem Boxendach fehlen (auf den Fotos zwei)
- [ ] Feine Punktlinie in den Logenfenstern bei m 126, nur aus der Nähe zu sehen
- [ ] Sandfarbener Fleck im Asphalt hinter der Bande bei m 138, aus dem Auto verdeckt
- [ ] Für die Gegengerade und Kurve 5 bis 13 gibt es keine Nachtfotos vom Streckenrand; Vergleich dort nur mit dem Luftbild
- [x] (25.12.) Boxenfront m 14 bis 65: Baukörper ragte vor Tore und Schilder, jetzt eine gemeinsame Linie
- [x] (25.12.) Lampen unter dem Segeldach hingen frei, sitzen jetzt am Gehäuse
- [ ] Anzeigetafel am Boxenende und drei hochkante Bildschirme (Fotos 01, 08) nicht gebaut
- [ ] Klein: sandfarbene Streifen auf dem Belag der Boxengasse m 110 bis 150 (hinter der Mauer, aus dem Auto nicht zu sehen), Kommandostand innen schwarz
- [x] (25.12.) Prüfläufe nach dem Boxenumbau: `klippf` 24 (592 Objekte), `klippd` 26, 20 Nahblicke sauber; Bahn nachts 116 bis 135, Weißabgleich neutral

## Kritiker Runde 1 (25.12.2026): durchgefallen, 5 A, 6 B, 1 C
Bilder: Mappe `mappen/bhr.js`; Koordinaten im Spielbild 1280 × 520.
- [x] (25.12. behoben: Fachwerk läuft überall unter der Haut) HK1 (A) Fachwerk unter dem Haupttribünendach verschwindet stückweise in der Dachhaut (Bild 03 links, 01 oben Mitte)
- [x] (25.12. behoben: einzelne Schalensitze, Stufen braun) HK2 (A) Haupttribüne und Tribüne Kurve 1: kniehohe Quader und durchgehende Sitzbretter statt einzelner Schalensitze (01, 02, 05)
- [~] (25.12.: Sockel bis zum Boden, aus dem Auto stimmig; von oben ist der Boden davor nachts sehr dunkel) HK3 (A) Tribünen Victory und Kurve 2/3 wirken schwebend, Frontwand endet frei über Schwarz (07 links, 06 rechts)
- [x] (25.12. behoben: Flächen nach Luftbild von Hand geführt) HK4 (A) Auslauf Kurve 1: Sand mit grauen Inseln statt Asphalt mit grünen Rändern und blauen Lackfeldern (04, 05); zuerst am Luftbild prüfen
- [x] (25.12. behoben: Kanten glatt, am Luftbild geprüft) HK5 (A) harte, amöbenförmige Kanten zwischen Asphalt und Sand (06, 11, 07)
- [x] (25.12. behoben: Bande und Zaun durchgehend) HK6 (B) Bande und Zaun vor der Tribüne Kurve 1 springen, rechtwinkliger Kasten (05, 04)
- [x] (25.12. behoben: Zelt cremeweiß) HK7 (B) Dach des Sakhir-Turms: Spitzen fast schwarz, Kragen zackig (04, 11)
- [x] (25.12. behoben: Fassade blauviolett beleuchtet) HK8 (B) Turmfassade zwischen den Lichtbändern schwarz (04)
- [x] (25.12. behoben: cremeweiß) HK9 (B) Zeltdächer von Boxen und Fahrerlager zu dunkel, sollen cremeweiß sein (03, 05)
- [x] (25.12. behoben: glatter Belag) HK10 (B) Asphaltkorn zu grob, wie Waschbeton (09, 12, 14)
- [x] (25.12. behoben: dunklere Kleidung, einige stehen) HK11 (B) Publikum zu bunt, zu hell, niemand steht (05, 02)
- [~] (25.12.: heller; ein brauner Streifen liegt dort laut Luftbild wirklich) HK12 (C) dunkelbrauner glatter Streifen hinter dem Randstein der letzten Kurve (18)

### Prüfung nach den Korrekturen (25.12.)
Vorerst fertig (Stand Spielberg). `klippf` 18, `klippd` 21 (vorher 24 und 26), die sechs davon an der Strecke aus Fahrersicht angesehen: kein Flimmern; `boxendicht` 0 Stellen; `splitter` 4 echte Querlinien; Weißabgleich −3,7 / +3,7, Helligkeit 127; 25 Fahrerblicke und die Mappe angesehen; Spielberg-Summe unverändert (245 / 11.324.171). Dreiecke im Mittel 719.000 auf 792.000 (Schalensitze), höchstens 1.193.000; Zeichenaufrufe 344 auf 308.
- [ ] Rest: Wieseninsel hinter der Victory-Tribüne, aus dem Auto nicht zu sehen
- [x] (26.12. belassen: Bremstafeln hängen in echt über der Werbung) Rest: Bremstafel 150 vor Kurve 1 steht vor der Aufschrift BAHRAIN
