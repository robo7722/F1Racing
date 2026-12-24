# Melbourne (Albert Park): Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Der Kritiker ist hier noch NICHT gelaufen. „Geprüft“ heißt: Bild aus einer Spielkamera vergrößert angesehen, neben Foto oder Luftbild, soweit vorhanden.

Fotos und Luftbild nur zum Vergleich benutzt, nicht im Repository. Lage der Gebäude: OpenStreetMap.

## Streckenlinie
Neu nach Karte und Luftbild gelegt (Linie, Startlinie, Boxenseite rechts, 5.233,3 m). Abgerollt über die ganze Runde geprüft: Die Fahrbahn liegt auf der Straße. **Alte Bestzeiten und Geister dieser Strecke sind dadurch ungültig.** Eine Probefahrt steht aus.

## Sichtmessung (`sicht.js`, größter Sehwinkel beim Fahren)
MSAC 43°, Bootshaus Powerhouse 41°, Lakeside-Gebäude 37°, Schule 29°, übrige Parkbauten 5° bis 29°; Pavillon auf der anderen Seeseite nur 2° (schlicht gelassen).

## Punktliste
- [x] Boden und Ausläufe: `MEL_RAND` aus dem abgerollten Luftbild; Kiesbetten links bei m 390 bis 475, 1105 bis 1165, 3455 bis 3535, 4130 bis 4200 und 4395 bis 4515, kein Kies hinter den Banden (20 Fahrerblicke)
- [x] Randsteine gelb-grün mit Betonstreifen, gelbe Randlinie, rote Lackbänder nach Luftbild und Fotos
- [x] Absperrungen an gemessener Lage, durchgehende Banden mit eigenen Marken, Schrift an den Übergängen nicht mehr angeschnitten
- [x] Boxengebäude nach Luftfoto: fünf Abschnitte, Dachschrift, Balkon mit Gästen, höherer Kopfbau, Kommandostände
- [x] Tribünen: Haupttribüne mit Dach, offene Tribünen, zwei Zeltdachtribünen in Kurve 1; keine fehlt (`__melTrib` leer)
- [x] Startportal, drei Fußgängerbrücken, Spitzzelte; Füße hinter der Bande
- [x] Parkbauten: Lakeside (rotes Dach), MSAC, Powerhouse, Schule, 280 Häuser aus der Karte
- [x] Bäume: 2.983 einzeln nach Luftbild, Eukalypten mit hellen Stämmen, 39 Palmen am Ufer einzeln eingetragen
- [x] See, Stege, Segeljollen, Skyline aus Fahrersicht
- [x] Zuschauer: Einzelpersonen auf den Tribünen und stehend auf der Wiese
- [x] Bremsspuren nur auf der Ideallinie (Vorwärts- und Rückblicke)
- [x] Gegenrichtung: fünf Blicke, nichts schwarz
- [x] Ladefehler keine, `FEHLER_SEITE []`, `__wzWeg` leer
- [x] Klipp-Prüfung: `klippf` 9 Meldungen, alle „Flimmern“ (vor der Nacharbeit 26); `klippd` zuletzt vor den letzten Korrekturen gelaufen (14, dieselben Stellen). Sieben betreffen Stoßkanten 0,1 bis 0,2 m über dem Boden an den Boxen, eine das Dach des Powerhouse, eine zwei Baumkronen; an Boxen und Powerhouse ist aus Fahrersicht nichts zu sehen, die Baumkronen sind nicht einzeln angesehen
- [x] Splitter: ein Kiesstreifen bei m 4513 lag unter der Fahrbahn, mit dem Stand von `grafik-modelle` behoben
- [x] `tex.js`: gezeichnet nur Banden, Schriften, Randsteine und Zielflagge; einfarbig ein Lambert-Werkstoff (9.800 m²), Glas und Kleinteile, der Lambert-Werkstoff ist nicht einzeln zugeordnet
- [x] Spielberg unverändert (Eckpunktsumme mit festem Zufall gleich), Montréal lädt ohne Fehler (vor der Übernahme von `grafik-modelle` geprüft)

- [x] Tribüne m 72 bis 172 rechts: leeres Dachgestänge durch Zeltdach ersetzt, Planen von unten heller (24.12., drei Fahrerblicke, `__perr []`)
- [x] Kantige Kurven und Dreiecke: 24 Fahrerblicke angesehen, glatt (24.12.)

## Kosten (12 Blicke, alter und neuer Stand mit derselben Messung)
| | vorher | nachher |
|---|---|---|
| Zeichenaufrufe im Mittel | 339 | 321 |
| Dreiecke im Mittel / höchstens | 640.000 / 1,16 Mio. | 629.000 / 1,10 Mio. |
| ohne Autos: Zeichenaufrufe | 265 | 247 |
| ohne Autos: Dreiecke im Mittel / höchstens | 322.000 / 482.000 | 310.000 / 429.000 |

Die Werte mit Autos schwanken von Lauf zu Lauf (Umbau in drei Läufen 567.000 bis 629.000).

## Offen
- [ ] **Boxengebäude, Entscheidung des Nutzers:** Der Bau von 1996 wurde nach dem Rennen 2026 abgerissen, der Neubau soll 2028 fertig sein. Gebaut ist das alte Gebäude nach Fotos.
- [ ] Zuschauerzahl 9.549 (vorher 23.921): weniger Tribünen, weil nur noch die stehen, die es dort gibt; wirkt an der Strecke voll, ist aber weniger
- [x] (24.12.) Bemalte Wiese in Kurve 1 (Foto 2022) fehlt
- [x] (24.12.) Zaunpfosten oben gerade statt zur Strecke gebogen
- [ ] Büsche hinter den Banden und Wiese recht gleichförmig
- [ ] Parkbauten außer Lakeside, MSAC und Powerhouse: Umriss nach Karte, kein Abgleich mit einem Foto
- [ ] Licht nicht mit einem Foto derselben Tageszeit verglichen; Flimmern in Bewegung nicht geprüft
- [x] (24.12.) Stämme einzelner naher Eukalypten im Gegenlicht noch leicht grünlich (m 840)
- [ ] Strecke nach dem Umbau nicht probegefahren

## Klipp-Prüfung 24.12.
`klippf` 6, `klippd` 3 Meldungen, alle Stellen aus der Nähe angesehen, unauffällig; keine Ladefehler.

## Kritiker Runde 1 (24.12.): durchgefallen
- [x] (24.12., Fototafeln bekommen aus der Nähe einzelne Blätter, am Bild geprüft) M1 A Laub aus der Nähe: klumpige Lappen mit runden Löchern (spiel_08, 10, 12); Foto: feine dichte Kronen
- [x] M2 A Randsteinanfang gerade abgeschnitten, blaugrüner Keil in der Wiese (spiel_12, 09); Foto: spitz auslaufend, Kunstrasen dunkler (29/59/39)
- [x] M3 A Kopfbau der Boxen glatter Quader (spiel_03); foto_02: abgestuft, türkise Fenster, Treppenturm mit Emblem, verglaste Ecke
- [x] M4 A Bemalte Wiese wie verzerrte Pinselstreifen (spiel_07); Foto: gleichmäßig eingefärbter kurzer Rasen
- [x] M5 A Schwarzer Keil unter dem Dachbogen des weißen Gebäudes, Dachplatte stumpf (spiel_13, 690–750 / 200–215)
- [x] M6 B Tribünendächer Kurve 1: Foto weiße Zeltdächer mit Giebeln, kräftige Stützen
- [x] M7 B Straßenmarkierungen des Parkkurses fehlen, Asphalt ohne Flicken (Leitlinie gebaut, Flicken nicht)
- [x] M8 B Palmen: Krone dichter, dunkler, hängende Wedel, dickerer Stamm
- [x] M9 B Bande im Gegenlicht fast schwarz (spiel_11 rechts)
- [x] M10 B Zuschauer am Hang nur dünnes Band, bricht ab, kein durchgehender Zaun (spiel_10, 09)
- [x] M11 B Zaun: Pfosten dichter, Netz feiner, Drähte wellig (spiel_13)
- [x] M12 C Startportal: Ampelkästen abgehängt, Bildschirm

## Klipp-Prüfung nach den Kritikerfunden (24.12.)
- [x] `klippf` 8 (vorher 54), `klippd` 1 Meldung; sechs Stellen aus Fahrersicht angesehen, nichts sichtbar; keine Ladefehler
- [ ] Reste: Asphaltflicken (M7), Probefahrt
