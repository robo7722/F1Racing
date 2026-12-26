# Mexiko: Punktliste und Funde (Stand 26.12.2026)

Grundlage: Luftbild Esri World Imagery (Wayback 02.12.2022 und 24.02.2025), OpenStreetMap, gefahrene Linie und Höhen aus den Positionsdaten von OpenF1. Fotos: Zuschauersicht je Tribüne (gpdestinations.com, oversteer48.com, thef1spectator.com), Rennwochenenden (autosport.com, Mercedes, Aston Martin). Kamerastandorte der Mappe: `tools/pruefen/mappen/mex.js`. Der Kritiker ist noch nicht gelaufen.

## Gebaut und am vergrößerten Bild geprüft
- [x] MX1 Streckenlinie, Fahrbahnbreiten und Höhen neu, Startplätze
- [x] MX2 Banden je Seite nach Luftbild, freie Züge an den Ausläufen, nur fiktive Marken; Ein- und Ausfahrt der Boxengasse geschlossen
- [x] MX3 Asphaltausläufe, Rasen und Randsteine nach Luftbild, Lackflächen (Kurve 1 bis 3, Esses, Stadion)
- [x] MX4 Stadion (Foro Sol) mit umlaufendem Kragdach, Rängen, Gästen, Durchfahrt und Bemalung; Podium
- [x] MX5 Boxengebäude mit zwei Balkonen, Gästen, elf Teamfeldern, Kommandoständen, Belag bis unter die Tore
- [x] MX6 Haupttribüne mit Segeldächern, übrige Tribünen an ihrem Standort, Zeltsuiten mit Gästen vor der Zielkurve
- [x] MX7 Palacio de los Deportes, ovale Halle mit türkisem Dach, Hallen östlich von Kurve 4 bis 6
- [x] MX8 Fußgängerbrücken als Stahlfachwerk, Straßenbrücke, zwei Brücken am Stadionausgang, Startbogen
- [x] MX9 Park aus dem Luftbildraster bepflanzt, niedrige Parkbauten statt erfundener Wohnblöcke, keine Wege hinter den Banden

## Alte Funde
- [x] VELOCE-Tafel m 2211 · [x] Lücken im Publikum und braune Dachunterseite im Stadion m 3700 · [x] grobe Tribünenrückseiten m 3764 (alle durch Neubau ersetzt)

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Boxengebäude 62 Grad, Haupttribüne 58, Tribüne m 2000 38, Tribüne Kurve 5 37, türkise Kuppel 34, Stadion Südrang 31, Nordrang 30, Palacio-Kuppel 27, Fußgängerbrücke 18, Hallen östlich m 1100 17, rotes Haus im Fahrerlager 2 (schlicht gebaut), Teamhäuser nicht zu sehen (entfallen).

## Prüfläufe (Endstand, Commit f6b69ec)
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen (216 Blicke), dazu Boxengasse von innen | vollständig auf Übersichtsblättern angesehen, kein neuer Fund |
| `boxendicht`, `boxen_flutung` | 0 offene Stellen; Boxengasse von der Fahrbahn aus nicht erreichbar (`boxen_flutung` zuletzt auf f431410, danach nur Büsche entfernt), Ein- und Ausfahrt am Bild geprüft |
| `innen_bande` | nichts Unzulässiges auf der befahrbaren Seite, am Stadionausgang nur Überhang ab 2,4 m Höhe |
| `gras_im_auslauf` | 7.155 Punkte, 0 Treffer |
| Lochsuche | 23.724 Strahlen, 0 leer |
| `splitter`, `dreiecke` | 0 Meldungen, 0 Keile |
| `ecken` | 103 Meldungen, überwiegend weiße Linien; zwölf Stellen angesehen, unauffällig, die übrigen nicht einzeln |
| `weiss` | Fahrbahn Rot gegen Grün −1,5, Blau gegen Grün +3,0 |
| `klippf` | 8 Meldungen, 70 geprüfte Objekte, 5.316 Punkte |
| `klippd`, alle Netze sichtbar, 1.500 Stichproben je Netz | 17 Meldungen, 120 Objekte, 17.692 Punkte |
| `klippf`, alle Netze sichtbar | 19 Meldungen, 120 Objekte, 5.484 Punkte. Arten angesehen, am Bild kein Flimmern: Lagen im Hausbausatz, Boxendecke, Startportal, Stadionstahl gegen Geländer; ein Busch im Wald bei m 3336 unauffällig |
| `tex` | gezeichnet nur Schilder und Ziellinie, einfarbig nur Kleinteile und Fernflächen |
| Ladefehler | `FEHLER_SEITE []`, keine ausgelassenen Bauten |
| Andere Strecken | Spielberg unverändert: 245 Netze, 11.324.171 Punkte, wie die Referenz; übrige Strecken nicht geladen |
| Leistung mit 22 Autos | 281 auf 328 Zeichenaufrufe, 811.000 auf 798.000 Dreiecke im Mittel, höchstens 1.496.000 auf 1.532.000 (Autos schwanken je Messung) |
| Leistung ohne Autos | 217 auf 253 Zeichenaufrufe, 532.000 auf 534.000 Dreiecke, höchstens 833.000 auf 838.000 |

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft; rund 40 Zeichenaufrufe mehr als vorher
- [ ] Frage an den Nutzer: Das Baseball-Stadion Alfredo Harp Helú steht in echt rechts der Startgeraden. In v2.33 wurde es auf Wunsch entfernt, deshalb nicht gebaut
- [ ] Die echte Ziellinie liegt rund 230 m von der Startlinie entfernt, im Spiel sind beide gleich
- [ ] Baumarten aus den gemeinsamen Fototafeln, darunter Fichten und Birken, nicht die Arten des Parks
- [ ] Bemalung im Stadion wechselt je Jahr: die Schmetterlinge eines Fotos und Sponsorenflächen fehlen
- [ ] helle Tribüne westlich der Boxen nicht gebaut
- [ ] Berge sind vom Auto aus hinter den Bäumen kaum zu sehen
- [ ] Fotos 07 und 11 der Mappe sind von 2015/16, die Hallen östlich von Kurve 4 bis 6 fehlen darauf
