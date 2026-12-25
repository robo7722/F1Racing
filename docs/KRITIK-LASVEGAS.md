# Las Vegas: Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri (Aufnahme 12.09.2025, ohne Rennaufbauten), Positionsdaten OpenF1, OpenStreetMap, Rennfotos 2023 bis 2025 aus Teammediatheken und Presse, Berichte zum Umbau Mirage/Hard Rock bis August 2026 (Fotos liegen nicht im Repository). Abgehakt wird erst nach Prüfung am vergrößerten Bild. Die Sphere ist unverändert (Vorgabe).

## Geprüft, ohne Änderung
- [x] Fahrtrichtung, Boxengasse links, Start und Ziel: gegen Luftbild und Positionsdaten geprüft
- [x] Höhen: gemessene Spanne 16 m auf der ganzen Runde, höchstens 3 % Gefälle. Bewusst eben gelassen (siehe Offen)
- [x] Hotels am Strip m 2960 bis 4100 an zehn Fahrerblicken neben Fotos: Venetian, Palazzo, Treasure Island, Caesars, Flamingo, LINQ, Harrah's, Casino Royale stimmig
- [x] Schiffe vor Treasure Island gibt es noch, die Vorstellung endete 2013

## Gebaut und am vergrößerten Bild geprüft
- [x] V1 Streckenlinie nach Luftbild und Positionsdaten neu, alte Linie lag bis 21 m daneben
- [x] V2 Banden je Seite gemessen, vier Ausläufe als eigene Züge, Betonabschnitte ohne Planen
- [x] V3 Randsteine je Seite nach Luftbild, rot-weiß mit Kartensymbolen wie auf den Fotos
- [x] V4 Lackfelder in Kurve 1, Kurve 3 und den Ausläufen der Sphere-Kurve und der letzten Kurven
- [x] V5 Boxengebäude Grand Prix Plaza: Garagen, leuchtende Vorkragung, zwei Balkongeschosse, Dachlinie rot, 553 Gäste
- [x] V6 Boxengasse mit Betonbelag, Schriftband und weißer Linie; Gehwegplatten entfernt
- [x] V7 Tribünen an neun Standorten (16 Gruppen, 9688 Personen), offene Gerüsttribünen mit Untersicht
- [x] V8 Lichttraverse mit Strahlern rundum, Seite je Abschnitt nach Foto, Lücken an Brücken
- [x] V9 Sieben Überwege und zwei Einschienenbahnen an echter Lage
- [x] V10 Hard Rock: Gitarrenturm und Bauzaun; Vulkan, Lagune und alte Mirage-Schriften entfernt, das Hotelhaus steht noch
- [x] V11 Licht: Fahrbahn heller, Flutlicht fast senkrecht, Sockelbauten von Venetian, Palazzo und Forum Shops nicht heller als die Bahn
- [x] V12 Himmel: an der gemeldeten Stelle m 2060 ist kein Mond und kein brauner Fleck mehr zu sehen, Luxor-Strahl weich, Stadtlichter am Horizont
- [x] V13 Felsen ohne Keile; Palmen auf dem Mittelstreifen
- [x] V14 Brückenverkleidung und Boxenschriftband ohne deckungsgleiche Flächen
- [x] V15 Boxenausfahrt: Boxenmauer endet offen (vorher Querwand mit verzerrter Schrift über der Ausfahrt), Vorfeld durchgehend Asphalt, Innenseite der Boxenmauer nicht mehr schwarz
- [x] V16 Fontänen warm goldweiß wie auf den Fotos, vorher kaltweiß

## Sichtbarkeit beim Fahren (`sicht.js`)
Geprüft wurden 48 Bauten sowie High Roller und Sphere. Alle sind von der Strecke aus zu sehen, am größten Expo-Halle, Palazzo-Sockel, Fashion Show und Miracle Mile (57 bis 70 Grad). Kaum zu sehen: Fontainebleau (3 Grad), dort nichts weiter bauen.

## Prüfläufe am Endstand
| Prüfung | vorher | jetzt |
|---|---|---|
| `dreiecke.js` Keile | 1362 | 3 |
| `klippd` | 37 | 20, Stellen aus Fahrersicht angesehen, nichts zu sehen |
| `klippf` | 51 | 74: 41 Stoßflächen in der Brückenverkleidung, 33 Laternen, Palmen und Bäume an Bauten; aus Fahrersicht angesehen, kein Flimmern und kein Durchstechen zu sehen |
| `ecken.js` | 16 | 19: 14 am Gehwegpflaster hinter den Banden, 5 am Rand der Auslaufflächen; Fahrbahn und Banden glatt |
| `splitter.js` | – | 0 |
| Lochsuche zwischen den Banden (6366 Strahlen) | – | 0 |
| `weiss.py` Fahrbahn | – | R−G −1,2, B−G +2,4 |
| `nachthell.py` | – | Bahn 85 bis 110; heller sind Lichtquellen, weiße Linien und Schriften sowie kleine angestrahlte Stellen |
| Aufrufe / Dreiecke Kamera 0 | 255 / 602.000 | 238 / 553.000 |
| Aufrufe / Dreiecke Kamera 2 | 259 / 724.000 | 244 / 681.000 |
| Texturen | 138 | 209 |
| Spielberg, Summe der Eckpunkte | 11.324.171 | gleich |

`FEHLER_SEITE` und `page_errors` leer. High Roller dreht, die Fontänen ändern ihre Höhe (beides an Werten gemessen). Leistung vor V15 und V16 gemessen.

## Offen
- [ ] Kritiker und Probefahrt stehen aus
- [ ] Strecke ist eben gebaut, in echt 16 m Spanne und höchstens 3 % Gefälle
- [ ] Bellagio Fountain Club und der Steg bei m 2490 fehlen
- [ ] Globus vor Harrah's und Abriss des Casino Royale: kein Beleg gefunden, Stand unverändert
- [ ] Umspannwerk m 1010 bis 1060 und Baumreihen an Koval und Sands nicht gebaut
- [ ] Kurve 3, Koval und Harmon: keine Fotos vom gleichen Standort, nur nach Luftbild und Karte geprüft
- [x] Pfeiler und Kommandostände aufgehellt
- [x] Laternenmasten sichtbar
- [x] Zweite Klipp-Prüfung: `klippf` 14, `klippd` 10 Stellen aus Fahrersicht angesehen, sauber; Weißabgleich nach Belagwechsel R−G −1,3, B−G +2,0
- [ ] Das Gesicht der Sphere schaut zur Zielseite, auf den Fotos zur Kurve (Sphere laut Vorgabe unverändert)

## Kritiker Runde 6 (25.12.2026, nach dem Neubau): durchgefallen
Bildnamen aus der Mappe (`tools/pruefen/mappen/vegas.js`).
- [x] VK1 (A) Eiffelturm: zwischen Mittelplattform und Spitze nur dünne Striche, in echt dichter leuchtender Gitterturm (spiel_11)
- [x] VK2 (A) Hotelturm endet unten mit gerader Kante über Schwarz, wirkt schwebend (spiel_08, 09)
- [x] VK3 (A) obere Boxengeschosse schwarz: Decken, Brüstungen und Glasfront nicht zu erkennen (spiel_01, 02)
- [x] VK4 (A) schwarze Klötze unter den Großbildschirmen am Strip (spiel_12, 13, 15, 16)
- [x] VK5 (A) Paris-Ballon: Leuchtrippen, Ornamentbänder und Schriftzug auf der Hülle fehlen (spiel_11)
- [x] VK6 (A) türkise Lackfläche: Rand gezackt, stumpfes Ende, grauer Streifen neben der weißen Linie (spiel_08, 09, 10)
- [x] VK7 (B) fernes Hochhaus zerfällt in Lichtfetzen (spiel_16, 07)
- [x] VK8 (B) Fenster hart schwarz-gelb gesprenkelt (spiel_16, 14)
- [x] VK9 (B) Lichttraverse zu dünn, Gittermasten fehlen, Strahler hängen statt oben zu sitzen (spiel_03, 08, 13)
- [x] VK10 (B) Boxengasse: Kommandostände ohne Personal, Mauerrückseite glatt, kein heller Beton vor den Garagen (spiel_04, 05)
- [x] VK11 (B) Kurve 1: Zaun endet frei, Gerüst in unterbrochenen Linien, Belagkeil spitz, Gebäude wirkt abgehoben (spiel_06)
- [x] VK12 (B) Bellagio-See: zwei Wasserfarben, kaltweiße Säulen vor goldenen Bögen, zwei gelbe Rauten auf der Bande (spiel_12)
- [~] VK13 (C) Reifenspuren schwächer als auf den Fotos (kräftiger gemacht; gebogene Driftspuren fehlen)

## Abschluss 25.12.2026: vorerst fertig
- `klippf` 58 und `klippd` neu gelaufen: Laternenköpfe vor Fassaden (Lichthof), Brückenverkleidung m 3062; aus Fahrersicht angesehen, sauber
- Rundgang alle 40 m in beide Richtungen (312 Blicke), keine Keile, keine Lücke in der Bande
- Reste: gebogene Driftspuren, Bellagio Fountain Club, Steg m 2490, Umspannwerk m 1010 bis 1060, Baumreihen Koval und Sands, Globus an Harrah's; kleiner schwarzer Pfosten vor den Schaumblöcken m 3215 rechts; Strecke eben gebaut (echt 16 m Spanne)
