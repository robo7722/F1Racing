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
- [ ] Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft; ohne Autos rund ein Drittel mehr Dreiecke als vorher
- [ ] Fassaden der Hospitality-Bauten: im Foto hellbraune Terrassen, im Spiel nachts dunkler, man sieht vor allem die Lichtkanten
- [ ] Musterbrücke, Fachwerkbrücke und Gebäudebrücke: nur Tagesfotos gefunden, nächtliche Helligkeit geschätzt
- [x] Südkehre: Bemalung im Innenfeld gebaut (JK1)
- [ ] Die grün-weiße Pfeilfläche an der Boxeneinfahrt (Foto 2025) ist im Spiel nach dem Luftbild 2026 rot; aktueller Stand am Rennwochenende unbekannt
- [ ] Doppelreihige Planen (Tafel über der Bande) in Kurve 1 und Südkehre fehlen
- [ ] Boxenfront und weißes Garagentor sind heller als die Fahrbahn (gemeinsamer Baustein, in echt innen beleuchtet)

## Selbstprüfung der Hauptsitzung (25.12.)
- [x] 24 Fahrerblicke ohne Fund, `klippf` und `klippd` je 6 Meldungen an hohen Dachkanten
- [x] Publikum überwiegend dunkel gekleidet (Fotos vom Rennabend), Stufen und Gerüst sichtbar
- [x] weiße Dächer der Kommandostände, Pfeiler, Kanten und Rolltor nicht mehr heller als die Fahrbahn
- [x] (26.12. belassen: Bremstafeln hängen in echt über der Werbung) Bremstafel 150 bei m 3900 steht vor der VELOCE-Schrift (klein)

## Kritiker, Runde 1 (25.12.2026): durchgefallen, 5 A, 6 B, 1 C
Mappe `mappe_jed`; Koordinaten x/y im Spielbild.
- [x] JK1 A: Innenfläche der Südkehre leer und sandfarben, im Foto vollflächig bunt bemalt (spiel_10, 640–1280/260–420)
- [x] JK2 A: Brunnen in der Südkehre: flacher Kegelstumpf statt gestaffelter Zylinder, Bögen und Arkadenring kaum sichtbar statt kräftig magenta, Strahlerkranz fehlt (spiel_10, 775–875/170–290)
- [x] JK3 A: Lackflächen Kurve 1 blasse Flecken statt sattem Violett mit klaren Formen (spiel_05); Nordkehre im Foto durchgehend blau (spiel_09, 1020–1280/310–520)
- [x] JK4 A: drei schwebende Lichtbögen über schwarzer Fläche, dahinter schwarze Stämme ohne Kronen (spiel_09, 15–395/308–350)
- [x] JK5 A: Hospitality-Bauten: gleichförmige petrolgrüne und gelbe Felder, Terrassen, Geländer, Gäste nicht erkennbar (spiel_08, spiel_07)
- [x] JK6 B: Gebäudebrücke rechts fast schwarz, Lichtlinie hängt frei, Fassade wie Schachbrett (spiel_12, spiel_06)
- [~] JK7 B: Moschee am Wasser: große Kuppel und Reihe kleiner Kuppeln nicht erkennbar (spiel_09, 640–800/175–280)
- [x] JK8 B: kleine Moschee gleichmäßig mattgrau, im Foto punktuell angestrahlt (spiel_07, 600–885/195–290)
- [x] JK9 B: Boxeneinfahrt eckige rote Fläche, im Foto geschwungener Keil mit weißem Rand, grünen Pfeilen, Magenta (spiel_01); vorher Luftbild 2026 daneben
- [x] JK10 B: Boxenlounge leere gelbgrüne Wände, ausgefranste Farbgrenze, Obergeschoss schwarz (spiel_02, 25–345/0–310)
- [x] JK11 B: Fahrbahn zu hell, 98 bis 110 statt 50 bis 75 auf den Fotos
- [x] JK12 C: Randsteinanfang mit abgeschnittenem grünem Stück, blaue Keile im weißen Feld, dunkler Schlitz (spiel_12, 1140–1280/445–495)

## Nach dem Kritiker (25.12.2026): vorerst fertig
Alle zwölf Funde behoben und am Bild geprüft; JK7 mit Rest (die große Kuppel ist aus der Nordkehre kaum zu erkennen).
- [x] Beim Nachsehen der Klipp-Meldungen selbst gefunden: Gäste standen frei in der Luft (m 400 bis 520). `K.W` zählt ab dem Bauursprung, die Gästeliste braucht Weltkoordinaten. Jetzt auf den Terrassen, Füße am Boden, offene Terrasse der Gebäudebrücke dunkel und mit Geländer wie auf dem Foto
- Prüfläufe Endstand: `klippf` 8 und `klippd` 7 Meldungen, alle aus Fahrersicht angesehen, keine zu sehen · `splitter` 0 · `dreiecke` 7 Keile in 51 bis 98 m, aus der Fahrt keiner zu sehen · `ecken` 169 an echter Bemalung · Boxengasse 0 offene Stellen · Weißabgleich Rot -1,3, Blau +2,5 · 330 Zeichenaufrufe, 764.000 Dreiecke mit 22 Autos · Spielberg-Summe unverändert · `FEHLER_SEITE []`

Reste: Palmen links an der Nordkehre sehr dunkel; Kern der Gebäudebrücke türkis statt beige; hellblaue Fläche m 4200 im Foto bunt; Bremstafel m 3900 vor VELOCE; zweireihige Planen fehlen; Handy-Bildrate.

- [x] (26.12.) Freie Banden auf Auslaufhöhe, Zugenden ohne Stufe (`zugende.js`: 0 Stufen, 0 eingesunken), sechs Stellen am Bild geprüft.
