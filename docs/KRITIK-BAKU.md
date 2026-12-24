# Baku: Punktliste und Funde (Stand 24.12.2026)

Grundlage: Esri-Luftbilder aus dem Wayback-Archiv (Lage: Stand 20.04.2022, Bäume und Randsteine zusätzlich 12.10.2025), OpenStreetMap (Straßen, Hausumrisse, Höhen), Fahrdaten von OpenF1 (Linie und Höhen), Fotos der Rennen 2022 bis 2025 (liegen nicht im Repository). Abgehakt wird erst nach Prüfung am vergrößerten Bild neben dem Foto.

## Geprüft, ohne Änderung
- [x] Fahrtrichtung (gegen den Uhrzeigersinn), Boxenseite links

## Gebaut und am vergrößerten Bild geprüft
- [x] B1 Streckenlinie, Breiten und Höhenprofil neu; Kurven 6, 7 und 19 nach Luftbild bis 5,2 m verschoben, beide Äste haben jetzt eigene Wände, die sich nicht mehr kreuzen
- [x] B2 Mauern rundum nach Luftbild, Ziegelmauer an der Altstadt (Kurve 8 bis 11), Fangzaun und lila Zaunplanen nach Foto
- [x] B3 Randsteine je Seite nach Luftbild, Lackfelder Kurve 1 (grün), 3 (blau), 6 und 16 (rot), 12 (dunkelgrau mit Schrift)
- [x] B4 Banden je Abschnitt eine fiktive Marke in den Farben der Fotos
- [x] B5 Boxen mit Segeldächern und Gästen, Haupttribüne mit Wellendach, weitere Tribünen an gemessener Lage, Überwege und Tafelportale
- [x] B6 Altstadtmauer mit Rundtürmen und Doppeltor, Jungfrauenturm, Philharmonie, Puppentheater, Regierungsgebäude, Hotels an der Zielgeraden, Flame Towers
- [x] B7 Häuserzeilen aus Kartenumrissen mit Höhe, helle Kalksteinfassaden; keine Zufallshäuser
- [x] B8 Rund 2.400 Bäume einzeln aus dem Luftbild, Kiefern und Laubbäume statt Fichten; doppelarmige Kugellaternen
- [x] B9 Licht und Asphalt neutral statt braun und violett
- [x] B10 Stelzentafeln entfernt: sie steckten an vier Stellen in Häusern, auf keinem Foto zu sehen
- [x] B11 Torbögen rund statt vieleckig
- [x] B12 Altstadtmauer, Türme und Doppeltor nach Kartenumriss statt entlang der Bande; langes Geschäftshaus m 2530 bis 2654 ergänzt, das still gefehlt hatte
- [x] B13 Philharmonie nach Foto 2023 neu: Rotunde mit Säulen, Balustrade und flacher Kuppel, Loggienturm, Eckbau mit Holzerkern, hinterer Säulenturm, Gartenpavillon
- [x] B14 Garagenfront folgt der Kante des Boxengebäudes: vorher standen Pfeiler, Teamschilder und weiße Leisten bei m 5857, 5979 und 112 versetzt

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Philharmonie 53 Grad (m 3562), Four Seasons 45 Grad (m 4082), Ismailiyya 34 Grad (m 2964), Puppentheater 29 Grad (m 4602), Regierungsgebäude 21 Grad (m 260), Crescent Hotel 17 Grad, Marriott 15 Grad, Jungfrauenturm 11 Grad (m 4394), Crescent City 6 Grad, Flame Towers 2 bis 3 Grad.

## Prüfläufe (24.12.2026)
- `klippf` 21 Meldungen, `klippd` 7: an den Boxen Stoßflächen unter der Terrasse (nah angesehen, nichts zu sehen), der Rest kleine Büsche an Hausrückseiten und hinter der Altstadtmauer
- `splitter` 0, `page_errors` leer, `FEHLER_SEITE []`, `__standWeg` leer, `__bakuWeg` zwei Häuser ohne Platz
- Lochsuche mit 5.391 Strahlen: kein Loch; `ecken.js` 12 Meldungen, angesehen, glatt (beides vor B13 und B14, die den Boden nicht ändern)
- `tex`: gezeichnet nur Lack, Banden, Schilder und Spuren; einfarbig sind Meer (eigener Shader), eine ferne Glaskuppel und weiße Kleinteile
- Kosten ohne Autos: vorher 216 Aufrufe und 703.000 Dreiecke im Mittel (höchstens 1.073.000), jetzt 240 und 857.000 (höchstens 1.263.000)
- Spielberg unverändert (Eckpunktsumme gleich). Singapur hat 360 Eckpunkte weniger, passend zu der gemeinsamen Änderung, die Klimageräte neben dem Dach weglässt; nicht einzeln angesehen

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, neues Höhenprofil, neue Wände)
- [ ] Rund 22 Prozent mehr Dreiecke als vorher; Bildrate nur am Handy messbar
- [ ] Philharmonie: Fensterrahmen im Spiel weiß, auf dem Foto dunkel
- [ ] Lackfeld Kurve 3 (m 1400 rechts) wirkt blass violett
- [ ] Tribüne m 4640 steht dicht vor dem Puppentheater (in echt ebenso)
- [ ] Zwei Häuser aus der Karte fehlen, weil sie in die Wandlinie ragen
