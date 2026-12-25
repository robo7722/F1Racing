# Jeddah: Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri (Aufnahme 25.01.2026, 0,31 m je Bildpunkt), OpenStreetMap, gefahrene Linie und Höhen aus den Positionsdaten von OpenF1, Fotos von den Rennwochenenden 2023 bis 2025 (racefans.net). Fotos liegen nicht im Repository. Ursprung 21,636 N, 39,1035 O. Die Blicke der Mappe stehen in `tools/pruefen/mappen/jed.js`.

## Gebaut und am vergrößerten Bild geprüft
- [x] J1 Streckenlinie neu nach Karte, Luftbild und gefahrener Linie; Länge 6195 m, Fahrbahnbreite 9,0 bis 17,3 m, Startlinie und 22 Startplätze, Boxen links, Kurve 13 mit 12 Grad Überhöhung, Höhen gemessen
- [x] J2 Banden je Seite gemessen, an offenen Ausläufen freie Züge nach Luftbild; Planen in den Farben der Fotos, nur fiktive Marken, ganze Tafeln, an Mauerecken beginnt eine neue
- [x] J3 Boxengasse an Ein- und Ausfahrt geschlossen
- [x] J4 Randsteine, Asphalt- und Betonflächen, Bemalung nach Luftbild 2026, Umrisse geglättet
- [x] J5 Boxengebäude mit Terrasse und Gästen, Haupttribüne mit Dach, Stahltribüne, Tribünen m 2120 und 5250
- [x] J6 Brücken: Musterbrücke, Fachwerkbrücke, helle Straßenbrücke, violette Brücke, Gebäudebrücke mit türkisem Kern, graue Brücke; Unterseiten nachts sichtbar
- [x] J7 Hospitality West und Ost (Terrassenbau an Kurve 1), Bildrahmen, Zelthallen, Portale, Pavillon, Skulpturen
- [x] J8 Corniche-Moschee, große Moschee mit Minarett, Glasturm, Hochhäuser, Promenadenhäuser, Skyline
- [x] J9 Palmen mit Stamm, Rasen und Sand nach Luftbild
- [x] J10 Nachtlicht: Strahler als Körper mit Linsen, Fahrbahn neutral und gleichmäßig, Lichtabnahme zwischen nahen Streckenteilen geglättet
- [x] J11 Bewegtes: Die Boote schaukeln weiter. König-Fahd-Fontäne entfernt: Sie steht 13,4 km südlich, wäre nur rund 1,3 Grad hoch und ist verdeckt. Riesenrad nicht gebaut: Es ist auf dem Luftbild 2026 nicht mehr da

## Alte Funde
- [x] Fahrbahn ungleich hell: jetzt 84 bis 119 (dunkelste Werte auf Reifenspuren) · [x] Stirnwand m 1564 entfallen · [x] Wolken nachts zu hell · [x] Türme goldgelb · [x] Lichtscheine ferner Masten als weiße Wolke
- [-] „Moschee steht auf Landzunge statt Pfählen“: Die schwimmende Moschee liegt weit außerhalb der Strecke und ist beim Fahren nicht zu sehen

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Haupttribüne 67 Grad, Stahltribüne 64, Tribüne m 5250 61, Hospitality West 57, Gebäudebrücke 55, helle Straßenbrücke 55, Boxengebäude 53, Tribüne m 2120 39, Hospitality Ost 37, Fachwerkbrücke 31, Terrassenbau Kurve 13 25, Skulptur Süd 18, Corniche-Moschee 17, Pavillon 13, Skulptur Nord 11 Grad. Die Musterbrücke wurde an einem falschen Punkt gemessen; am Bild ist sie ab m 3350 gut zu sehen.

## Prüfläufe
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen | 310 Blicke angesehen (Stand `c1c3f69`), Funde behoben, danach nur die betroffenen Stellen erneut |
| `boxendicht` | 0 offene Stellen; Ein- und Ausfahrt am Bild geprüft |
| `weiss` | Fahrbahn Rot gegen Grün −1,2, Blau gegen Grün +2,3 |
| `nachthell` | Fahrbahn 84 bis 119. Heller sind nur Schrift, Lack, weiße Linien, Randsteine, gelbe Planen, erleuchtete Räume und die Boxenfront |
| `klippf` / `klippd` | je 6 Meldungen (2.918 Punkte, 322 Objekte): Dachkanten in 10 bis 20 m Höhe und ein Bauteil im Sockel des Terrassenbaus m 252, aus der Fahrt nicht zu sehen |
| `splitter` | 0 Meldungen |
| `ecken` | 174 Meldungen, fast alle an echter Bemalung; die zehn stärksten Stellen vergrößert angesehen, glatt |
| `dreiecke` | 7 Keile (51 bis 98 m entfernt), 742 Falten an gewölbten Körpern (Moschee, Skulptur, Terrassenbau); aus der Fahrt keine zu sehen |
| Lochsuche | 10.704 Strahlen; Treffer nur 24 bis 73 m neben der Strecke im Dunkeln hinter den Zäunen |
| `tex` | gezeichnet nur Schilder, Lack, Fenster, Boxenschilder, Zielkaro |
| Ladefehler | `FEHLER_SEITE []`, 24 Bauten, `__jedBauF`, `__wzWeg` und `__standWeg` leer |
| Andere Strecken | Spielberg: Eckpunktsumme unverändert (245 Netze, 11.324.171 Punkte), Endstand; Abu Dhabi lädt ohne Fehler, die übrigen wurden nicht geladen |
| Leistung mit 22 Autos | 274 auf 328 Zeichenaufrufe, 692.000 auf 731.000 Dreiecke im Mittel, höchstens 1.226.000 auf 1.126.000 |
| Leistung ohne Autos | 211 auf 278 Zeichenaufrufe, 438.000 auf 574.000 Dreiecke, höchstens 681.000 auf 859.000 |

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft; ohne Autos rund ein Drittel mehr Dreiecke als vorher
- [ ] Fassaden der Hospitality-Bauten: im Foto hellbraune Terrassen, im Spiel nachts dunkler, man sieht vor allem die Lichtkanten
- [ ] Musterbrücke, Fachwerkbrücke und Gebäudebrücke: nur Tagesfotos gefunden, nächtliche Helligkeit geschätzt
- [ ] Südkehre: Die große Bemalung im Innenfeld (Foto von oben) ist nicht gebaut; aus dem Auto verdeckt sie die Bande, aus erhöhten Kameras fehlt sie
- [ ] Die grün-weiße Pfeilfläche an der Boxeneinfahrt (Foto 2025) ist im Spiel nach dem Luftbild 2026 rot; aktueller Stand am Rennwochenende unbekannt
- [ ] Doppelreihige Planen (Tafel über der Bande) in Kurve 1 und Südkehre fehlen
- [ ] Boxenfront und weißes Garagentor sind heller als die Fahrbahn (gemeinsamer Baustein, in echt innen beleuchtet)

## Selbstprüfung der Hauptsitzung (25.12.)
- [x] 24 Fahrerblicke ohne Fund, `klippf` und `klippd` je 6 Meldungen an hohen Dachkanten
- [x] Publikum überwiegend dunkel gekleidet (Fotos vom Rennabend), Stufen und Gerüst sichtbar
- [x] weiße Dächer der Kommandostände, Pfeiler, Kanten und Rolltor nicht mehr heller als die Fahrbahn
- [ ] Bremstafel 150 bei m 3900 steht vor der VELOCE-Schrift (klein)
