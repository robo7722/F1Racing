# Katar (Lusail): Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri (Aufnahme 24.09.2025), OpenStreetMap, gefahrene Linie und Höhen aus den Positionsdaten von OpenF1, Fotos der Rennwochenenden 2023 bis 2025 (racefans.net, oversteer48.com, planetf1.com, marhaba.qa, thepeninsulaqatar.com) und tilke.de. Fotos liegen nicht im Repository. Ursprung 25,489077 N, 51,449681 O (Startlinie), Länge 5421,8 m.

## Gebaut und am vergrößerten Bild geprüft
- [x] Q1 Streckenlinie und Höhen neu, Start- und Ziellinie, Startplätze, Boxen rechts
- [x] Q2 Banden je Seite nach Luftbild, freie Züge an offenen Ausläufen, nur fiktive Marken, nachts gleichmäßig sichtbar
- [x] Q3 Boxengasse an Ein- und Ausfahrt geschlossen, Belag innen mit heller und dunkler Spur bis an die Bauten
- [x] Q4 Kiesbetten, Asphaltausläufe, Randsteine und Bemalung nach Luftbild und Rennfotos, Ornamentband an der Zielgeraden (Muster 2025) als eigene Textur
- [x] Q5 Boxengebäude (402 m) mit Terrassen, Gästen, V-Stützen, violettem Licht wie auf den Rennfotos, 15 Kommandostände; Medienzentrum, Fahrerlagerpavillon, begrüntes Haus an der Boxenausfahrt
- [x] Q6 Haupttribüne mit Dach, Nordtribüne mit Fahnen, Tribünen Kurve 2 und 3, Tribüne Kurve 16
- [x] Q7 Lusail Club mit Gitterdach, Haus im Innenfeld, Lusail Hill, Gitterdächer m 4617, fünf Großbildschirme
- [x] Q8 Portale m 971, 1339, 2093, 3410, 3845, 4452 und Startportal m 28
- [x] Q9 Nachtlicht: Flutlichtmasten (27 m) mit Linsenlampen, Fahrbahn neutral und gleichmäßig, Umgebung dunkler
- [x] Q10 Bewuchs am Club, an der Boxenausfahrt und auf dem Hügel, sonst Wüste

## Alte Funde
- [x] Fahrbahn sehr hell · [x] Lampenfelder ohne sichtbare Masten · [x] Banden fast schwarz · [x] Boxendach zu hell (jetzt dunkler als die Fahrbahn) · [x] zwei Tribünen fehlen · [x] Lusail Club zu flach

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Haupttribüne 76 Grad, Nordtribüne 74, Boxengebäude 71, Haus im Innenfeld 59, Tribünen Kurve 2 und 3 59, Tribüne Kurve 16 54, Medienzentrum 49, Lusail Hill 44, Haus Boxenausfahrt 34, Lusail Club 33, Gitterdach 25, Fahrerlagerpavillon 21.

## Prüfläufe
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen | 272 Blicke angesehen (Stand `c5d2aa6`), fünf Funde behoben, danach nur die betroffenen Stellen erneut |
| `boxendicht` | 0 offene Stellen (Endstand); Ein- und Ausfahrt aus der Boxengasse angesehen |
| `weiss` | Fahrbahn Rot gegen Grün −1,2, Blau gegen Grün +2,5 (Stand `5e93995`) |
| `nachthell` | Fahrbahn in 14 der 18 Mappenbilder rund 98 bis 111; 76 bis 85, wo Boxengasse, Randfläche oder Reifenspur im Messfeld liegt. Heller sind Ornamentband, Lack, weiße Linien, Randsteine, Sandflächen, gelbe Planen, erleuchtete Boxen und das Clubdach |
| `klippf` (alles sichtbar geschaltet) | Zwischenstand 0, Endstand 1 Meldung (2.755 Punkte, 83 Objekte): Wandkante unten an der Nordtribüne m 220, angesehen, von der Strecke durch die Bande verdeckt. Fensterpfosten am Medienzentrum behoben |
| `klippd` | zwei Meldungen an der Startampel, behoben; danach nicht erneut gelaufen |
| `splitter` | 0 Meldungen (Stand `5e93995`) |
| `ecken` | 126 Meldungen, die stärksten an echter Bemalung, vergrößert angesehen, glatt |
| `dreiecke` | 0 Keile, 80 Falten |
| Lochsuche | 11.579 Strahlen, 1 Treffer genau auf der Wandlinie m 400, von oben und aus Fahrersicht angesehen, kein Loch |
| `tex` | gezeichnet nur Schilder, Boxenschilder, Zielkaro |
| Ladefehler | `FEHLER_SEITE []`, alle 15 Bauten gemeldet, `__wzWeg` und `__standWeg` leer |
| Andere Strecken | Spielberg: Eckpunktsumme unverändert (245 Netze, 11.324.171 Punkte); übrige Strecken nicht geladen |
| Leistung mit 22 Autos | 280 auf 296 Zeichenaufrufe, 719.000 auf 731.000 Dreiecke im Mittel, höchstens 1.329.000 auf 1.382.000 |
| Leistung ohne Autos | 221 auf 237 Zeichenaufrufe, 466.000 auf 477.000 Dreiecke, höchstens 669.000 auf 722.000 |

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft
- [ ] Haus im Innenfeld (m 1186 bis 1287): kein Foto gefunden, das ihm sicher zuzuordnen ist; gebaut nach Luftbild und Karte
- [ ] Violette Leuchtwand von einem Rennfoto nicht gebaut
- [ ] Ornamentband und Lackfarben wechseln je Jahr; gebaut ist das Muster 2025, Fotos von 2023 zeigen Türkis und Rosa
- [x] (25.12.) Lusail Club: brauner Naturstein, angestrahlter Kern bis unters Dach, geschlossenes dunkles Dach mit feinen Lichtlinien; neben dem Foto geprüft
- [x] (25.12.) Sockelwand der Haupttribüne heller, Fahrbahn dunkler, Sand und Kies sandbeige statt grau, violette Decken mit Verlauf; neben den Fotos geprüft
- [ ] Kleiner grüner Bodenfleck zwischen Nordtribüne und Zaun, nur aus erhöhter Kamera zu sehen
- [ ] Boxenfront heller als die Fahrbahn (gemeinsamer Baustein, in echt innen beleuchtet)

## Prüfläufe nach dem Fotoabgleich (25.12.)
- [x] `klippf` 1 Meldung (dieselbe verdeckte Wandkante m 218), `dreiecke` 0 Keile, keine Seitenfehler
- [x] Weißabgleich: Fahrbahn Rot 3, Blau 1,5 über Grün, helle Stellen 2,6 und 0; Helligkeit 85
- [x] Nachthelligkeit an 18 Blicken: heller als die Bahn sind nur Lack, Banden im Flutlicht, Sand am Rand und beleuchtete Boxen
- [ ] Bereit für den Kritiker
