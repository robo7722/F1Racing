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
- [ ] Probefahrt des Nutzers (neue Linie, Höhen, Banden)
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
- [x] Kritiker gelaufen, siehe Runde 1

## Kritiker, Runde 1 (25.12.2026): durchgefallen, 5 A, 6 B, 1 C
Mappe `mappe_qat`; Koordinaten x/y im Spielbild.
- [x] QK1 A: ausgefranster grüner Grasfleck mit gelbem Saum und kahle graubraune Fläche vor der Nordtribüne; Foto: Betonmauer, Geländer, Weg, Zaun, kein Gras (spiel_04 500–550/315–445, spiel_05 720–775/315–375). **Behoben 25.12.:** Ursache: Das Geländeband malte Rasen und Asphalt der Bodenkarte deckungsgleich über den eigenen Sand. In der Wüste zeigt Katar jetzt nur Sand hinter den Banden; spiel_04 und 05 neu aufgenommen, kein Grün mehr. Weg und Lampenpfosten am Zaun fehlen weiter
- [x] QK2 A: tiefschwarzer Keil zwischen Bande und Boden dahinter (spiel_04 600–770/290–520, spiel_05 510–650/300–520); Ursache messen: Loch, Graben oder Schatten. **Behoben 25.12.:** Ursache: kein Loch und kein Schatten, sondern die schwarze Rückseite der Planen und die dunkle Schürze der Bande. Schürze jetzt in Sand, Planenrückseite schwach sichtbar; an spiel_04 und 05 geprüft
- [x] QK3 A: Randsteinfelder viel zu lang, Fotos zeigen schmale, dicht gereihte Streifen; weiße Felder schwimmen als Schollen im weinroten Lack (spiel_12, 08, 09, 10); Feldlänge an Foto und Luftbild messen. **Behoben 25.12.:** Feldlänge widerlegt: Luftbild vom 24.09.2025, alle 36 Randsteine mit Periode 4,85 bis 4,9 m, also Felder von 2,4 m (Spiel 2,5 m); auf Telefotos wirken sie gestaucht. Gegenprobe Foto 12: zwischen den Tafeln 150 und 100 liegen rund 11 weiße Felder, also etwa 4,5 m Periode; auch dort haben die Zwischenfelder die Farbe des Lacks, die „Schollen“ sind echt. Die weißen Querlinien in den Lackbändern sind echt, waren aber zu breit: jetzt 0,45 m statt 0,9 m
- [x] QK4 A: Boxengebäude nachts zu dunkel, Violett nur an Deckenunterseiten mit harten Kanten; Foto_06: Stützen, Decken, Rückwände violett, Gesimse hell, Reihen weißer Strahler unter den Dachkanten (spiel_06, 18, 02). **Behoben 25.12.:** Rückwände, Decken und Stützen beider Terrassen violett, Gesimse heller, Strahlerreihen unter den Dachkanten; an spiel_06, 18, 02 neben Foto 6 geprüft
- [x] QK5 A: Lusail Club: Dach dichtes gleichmäßiges Wabennetz und insgesamt orange, Foto_01: wenige unregelmäßige eckige Linien auf dunkler Untersicht, große schräge Y-Stützen, umlaufende Terrassen mit Gästen; davor niedriges Buschwerk statt Laubbäumen (spiel_01, 12). **Behoben 25.12.:** Untersicht dunkelbraun, wenige unregelmäßige Linien, stärkere verzweigte Stützen, Dachterrasse ringsum mit Gästen, davor nur niedriges Buschwerk; an spiel_01 geprüft
- [x] QK6 B: Zuschauer auf den Boxenterrassen schwarz und starr, kein Geländer; Foto_06 dichte beleuchtete Reihen, viele in Weiß (spiel_18, 02, 06). **Behoben 25.12.:** drei Reihen je Terrasse, schwach beleuchtet, viele in Weiß, Brüstung mit Handlauf
- [x] QK7 B: Boxenfront: helle Kalksteinpfeiler, weiße Tore mit großen Nummern, Bildschirme darüber, heller Betonstreifen davor fehlen (spiel_03, foto_03). **Behoben 25.12.:** eigene Front: Kalksteinpfeiler, weiße Rolltore mit Fensterband und Nummern (45 am Nordende), Bildschirm über jedem Tor, Boxen der Teams offen, hellerer Betonstreifen; an spiel_03 neben Foto 3 geprüft
- [x] QK8 B: Sand und Kies graubraun und matt, Fotos hell sandgelb; echter Kies grau und grobkörnig (spiel_11, 07, 16; foto_01, 06, 07, 11). **Behoben 25.12.:** Sand und Kies heller und gelber eingestellt; an spiel_07, 11, 17 geprüft. Etwas dunkler als auf den Fotos gelassen, damit der Boden nachts nicht deutlich heller als die Bahn wird
- [x] QK9 B: Flutlichtmasten uneinheitlich (nahe nur winzige Punkte, ferne runde Kugeln), kein Lichtdunst am Himmel (spiel_10, 07, 17; foto_10, 01). **Behoben 25.12.:** drei Reihen Strahler auf breitem Rahmen, ein Lichthof mit kurzer Reichweite (die Kugeln in der Ferne kamen von 480 m Reichweite), bläulicher Lichtschein je Mast
- [x] QK10 B: gelbes Portal zu klein und einseitig behängt, Foto_09 hohe Tafel über die ganze Fahrbahnbreite (spiel_09, 16). **Behoben 25.12.:** Tafel 30 m breit und 4 m hoch, mittig über der Fahrbahn; an spiel_09 und aus der Nähe geprüft
- [x] QK11 B: leere beige Rahmenbauten in Kurve 16 (spiel_15 78–460/237–278, 858–1280/234–280): am Luftbild klären, was es ist. **Behoben 25.12.:** Luftbild m 4617: echte Unterführungsrampen, an beiden Rampenmauern verzweigte Stützen mit Astgitter im Stil des Club-Dachs. Statt der Rahmen jetzt so gebaut; Höhe geschätzt, ein Bodenfoto gibt es nicht
- [x] QK12 C: gelbe Fläche ohne Träger (spiel_11 60–97/243–250, spiel_17 827–845/254–262), helle zerrissene Formen am Himmel (spiel_05 52–92/210–238). **Behoben 25.12.:** gelbe Fläche war das 4 km entfernte Lusail-Stadion (echt), jetzt nur ein schwacher Schimmer; die hellen Formen am Himmel waren Lichthöfe ferner Masten, mit QK9 behoben
- [ ] Beobachtung (kein Fund): Haus spiel_08 (555–1003/150–290) wirkt wie ein Rohbau

## Prüfläufe nach den Kritikerfunden (25.12.)
- [x] Einmal vor den letzten zwei Kleinkorrekturen (Tafel m 4452 grüner, Strahlerflächen unter dem Dach der Haupttribüne 4 cm tiefer): `dreiecke` 0 Keile, `splitter` 0, `boxendicht` 0 offene Stellen, `ecken` 129 Meldungen (vorher 126, mehr nur bei den Bodenumrissen), Rundblick alle 80 m in beide Richtungen angesehen
- [x] Weißabgleich Fahrbahn: Rot 3, Blau 1,5 über Grün, Helligkeit 85, unverändert
- [x] `klippf` am Endstand: 4 Meldungen (vorher 7; dazwischen 11, davon 7 an den neuen Strahlerflächen behoben). Übrig: zwei Stellen am Medienzentrum (Pfosten im Glas, m 5082 und 5102), zwei an der Rückseite des Boxengebäudes 50 m neben der Bahn. Aus den Maßen im Code als harmlos beurteilt, nicht einzeln aus der Nähe angesehen
- [x] `klippd` vor der Korrektur dieselben 11 Meldungen wie `klippf`, danach nicht erneut gelaufen
- [x] Nachthelligkeit an 18 Blicken: heller als die Bahn sind Sand, Kies, Lack, Banden, Lampen, Fenster und die angestrahlte Boxenfront; Tribünen, Dächer und Publikum nicht
- [x] Leistung mit Autos: 316 Aufrufe, 783.000 Dreiecke (vorher 296 und 731.000); ohne Autos nicht neu gemessen
- [ ] Weg und Lampenpfosten am Zaun vor der Nordtribüne fehlen; Sand etwas dunkler als auf den Fotos; Höhe der Stützen in Kurve 16 geschätzt

## Abschluss der Hauptsitzung (25.12.2026): vorerst fertig
- [x] alle 18 Mappenblicke nach den Korrekturen erneut angesehen, stimmig; Weißabgleich Rot +3, Blau +1,5
- [x] Lichtschein der Masten blau wie auf den Rennfotos
- [x] `klippf`-Stellen am Medienzentrum (m 5082, 5102) aus der Nähe angesehen: ein Schild steckte halb in der Stirnwand, entfernt; der dunkle Spalt daneben ist die Lücke zwischen zwei Gebäuden
- Nach den letzten Änderungen (Lichtschein, Schild) wurden `klippf` und `klippd` nicht noch einmal gestartet

Reste: Haus im Innenfeld schlicht (kein Foto), Weg und Lampenpfosten vor der Nordtribüne fehlen, violette Leuchtwand fehlt, Handy-Bildrate.
