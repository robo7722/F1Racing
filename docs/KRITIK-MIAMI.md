# Miami: Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri World Imagery (Aufnahme 05.04.2023), OpenStreetMap, gefahrene Linie aus den Positionsdaten von OpenF1, Geländehöhen USGS 3DEP, Fotos der Rennwochenenden 2024 bis 2026 (racefans.net, motorsport.com, f1destinations.com, f1experiences.com) und Tribünenseiten von f1miamigp.com. Fotos liegen nicht im Repository.

## Gebaut und am vergrößerten Bild geprüft
- [x] MI1 Streckenlinie und Höhen neu, Start- und Ziellinie, Startplätze
- [x] MI2 Banden je Seite nach Luftbild, freie Züge an offenen Ausläufen, nur fiktive Marken
- [x] MI3 Asphaltausläufe, Randsteine und Bemalung nach Luftbild und Rennfotos; Türkis an elf Fotos gemessen, Kurve 1 in Blau nach Fotos 2026
- [x] MI4 Boxengasse an Ein- und Ausfahrt geschlossen
- [x] MI5 Stadion mit Dach, vier Masten und Rampen, Boxengebäude mit Terrassen und Gästen, Haupttribüne
- [x] MI6 Tribünen Kurve 1, 11, 12, 17 und Tennistribüne, Klubs an Kurve 1, 3, 5, 10, 14, 19 und Nord, Terrassenhaus an der Ziellinie, Strandklub, Zeltreihe
- [x] MI7 Marina mit gemaltem Wasser, stehenden Booten, Pavillon und Halle; Fußgängerbrücken, Autobahnbrücken, Kanal, Rundbau, Trainingshalle
- [x] MI8 Palmen und Laubbäume nach Luftbild, Parkplätze hinter den Banden als Wiese, Sichtschutz an der langen Geraden
- [x] MI9 Seilbahn entfällt

## Alte Funde
- [x] Dachunterseiten schwarz · [x] Betonmauern bläulich (Himmelslicht neutral gestellt) · [x] Boxenschild teils verdeckt · [x] Tribüne auf der Auslauffläche · [x] Unterbau leer · [x] durchgehendes Türkis · [x] echte Marke am Stadion durch erfundene ersetzt

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Tribüne Kurve 12 73 Grad, Klub Kurve 3 68, Zeltreihe 66, Haupttribüne 60, Tribünen Kurve 1 und 17 60, Klub Kurve 14 59, Tribüne Kurve 11 59, Klub Kurve 5 58, Strandklub 55, Klub Kurve 1 54, Klub Kurve 10 53, Terrassenhaus 49, Tennistribüne 48, Boxen 45, Klub Nord 44, Klub Kurve 19 43, Marinapavillon 40, Marina 36, Rundbau 33, Trainingshalle 23, Brücken 20 bis 39, Bürobau 9.

## Prüfläufe
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen | vollständig angesehen (vor den letzten Änderungen), vier Funde behoben; Kurve 1 und Terrassenhaus danach einzeln angesehen |
| `boxen_flutung` | geschlossen (118.307 m² befahrbar, Endstand); Gegenprobe mit weggeklappter Bande schlägt an (736.813 m²). `boxendicht` gibt an den offenen Ausläufen Fehlalarme |
| `gras_im_auslauf` | 31.808 Punkte, 1 Treffer am Bandenfuß m 5116 (vorher 69) |
| Lochsuche | 9.877 Punkte, 1 Treffer m 3320 genau unter der Wandlinie, verdeckt |
| `innen_bande` | auf der befahrbaren Seite nur Schaumblöcke und Bremstafeln |
| `weiss` | Fahrbahn Rot gegen Grün +2,3, Blau gegen Grün +1,8 |
| `klippf` (alles sichtbar geschaltet, Endstand) | 19 Meldungen an 4.510 Punkten und 582 Objekten; die Stellen des vorigen Laufs (22) alle angesehen, eine echt und behoben; die neuen am Terrassenhaus aus Fahrersicht angesehen, kein Flimmern zu sehen |
| `klippd` | dieselben Stellen wie `klippf`; vor den letzten Änderungen gelaufen |
| `splitter` | 0 Meldungen (Endstand) |
| `ecken` | 90 Meldungen im Endstand; 20 des vorigen Laufs (73) angesehen, meist Wiesenkanten hinter Banden, dazu Kurve 1 im Endstand; die übrigen nicht einzeln |
| `dreiecke` | 16 Keile am Stadion in rund 100 m Entfernung, nicht zu erkennen |
| `tex` | gezeichnet nur Schilder, einfarbig nur Kanalwasser und Kleinteile |
| Ladefehler | `FEHLER_SEITE []`, keine ausgelassenen Bauten |
| Andere Strecken | Spielberg: Eckpunktsumme unverändert (245 Netze, 11.324.171 Punkte); übrige Strecken nicht geladen |
| Leistung mit 22 Autos | 281 auf 260 Zeichenaufrufe, 757.000 auf 638.000 Dreiecke im Mittel, höchstens 1.538.000 auf 1.334.000 |
| Leistung ohne Autos | 227 auf 206 Zeichenaufrufe, 543.000 auf 419.000 Dreiecke, höchstens 866.000 auf 662.000 |

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft
- [ ] Bemalung wechselt je Jahr: Grundlage Luftbild 2023, nur Kurve 1 auf den Stand 2026 gebracht. Lage und Breite des blauen Felds am Ausgang von Kurve 1 sind aus Fotos geschätzt, nicht gemessen
- [ ] Klub an Kurve 1: im Foto 2026 höher, breiter und gerundet, dicht an der Boxenausfahrt; im Spiel kleiner und kantig
- [ ] Marina-Pavillon: im Foto zwei breite Ebenen mit hellen Stoffkabinen, im Spiel schmaler und höher
- [ ] Tribüne Kurve 17 steht im Blick weiter weg und wirkt kleiner als auf dem Foto
- [ ] Brücke an Kurve 3 und Kurve 16: kein Foto vom selben Standort gefunden, deshalb nicht in der Mappe
- [ ] Ein Bildschirm bei m −330 ausgelassen, weil er zu nah an der Fahrbahn stünde

## Eigene Prüfung 25.12.
- [x] Rundgang alle 40 m in beide Richtungen (270 Blicke): stimmig, keine Keile, keine Löcher
- [x] `klippf` 36 und `klippd` 12 Meldungen aus Fahrersicht angesehen: nichts zu sehen; dabei gefunden und behoben: Goldrand des Dachzeichens stach durch das Stadiondach
- [x] `splitter` 0; `innen_bande.js`: innen stehen nur Bremstafeln und Aufprallblöcke
- [x] Weißabgleich Fahrbahn +2,2/+1,7, neutral; `ecken` 90 Meldungen, im Rundgang nichts Eckiges; `dreiecke` 16 Keile am fernen Stadion, nicht zu erkennen
- [x] Nach der Übernahme von Miami auf Ladefehler geprüft: Katar, Bahrain, Singapur, Suzuka (je 12 Rundblicke, ohne Fehler, keine dunklen Sandflecken)

## Kritiker Runde 1 (25.12.): durchgefallen, 5 A, 5 B, 2 C
- [x] (26.12., gebaut und am Bild geprüft) MI1 (A) Boxengebäude: oberstes Deck ist ein graues Dach ohne Menschen; in echt drittes offenes Deck mit weißer Brüstung, dichtem Publikum und zwei Bildschirmen in schrägen Rahmen
- [x] (26.12., gebaut und am Bild geprüft) MI2 (A) Stadiondach wirkt wie dünne weiße Folie mit Kachelnähten; in echt mittelgraue Platte mit dunklem Fachwerk, Betonpfeiler, rundes Zeichen
- [x] (26.12., gebaut und am Bild geprüft) MI3 (A) Lackfarben Kurve 1: Blau blass und lila (83,108,165) statt (54,115,218); Türkis stumpf (92,149,164) statt (18,220,220)
- [x] (26.12., gebaut und am Bild geprüft) MI4 (A) Scheitel Kurve 1: türkises Band endet quer, grauer Streifen, Randstein beginnt mit Lücke als Spitze
- [x] (26.12., gebaut und am Bild geprüft) MI5 (A) Umfeld Klub und Tribüne Kurve 18/19: allein auf leerer Wiese, Klub auf grauem Sockel
- [x] (26.12., gebaut und am Bild geprüft) MI6 (B) Marina-Pavillon zu klein und schmal, Kabinen oben und Stoffverkleidung fehlen, Rautenmuster grob
- [x] (26.12., gebaut und am Bild geprüft) MI7 (B) Palmen: flache Schirme aus breiten Blättern statt hoher Palmen mit überhängenden Fiederwedeln
- [x] (26.12., gebaut und am Bild geprüft) MI8 (B) graue Wand hinter der Tribüne an Kurve 17
- [x] (26.12., gebaut und am Bild geprüft) MI9 (B) Sichtschutzzaun Gegengerade wirkt wie Wellblech statt mattem Stoff mit weichen Falten
- [x] (26.12., gebaut und am Bild geprüft) MI10 (B) Publikum auf den Boxenbalkonen nur eine lockere Reihe
- [x] (26.12.) MI11 (C) Start-Ziel-Linie: Karos grau, Randlinie unterbrochen, Fahrbahn davor vollflächig türkis statt grau
- [x] (26.12., gebaut und am Bild geprüft) MI12 (C) Schrägstützen des Stadiondachs ohne Anschluss

- [x] (26.12.) Stufen der freien Banden m 3318, 3388, 3476 behoben (`zugende.js`: 0), am Bild geprüft.
