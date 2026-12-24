# Interlagos (São Paulo): Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Der Kritiker ist hier noch NICHT gelaufen. „Geprüft“ heißt: Bild aus einer Spielkamera vergrößert angesehen, neben Foto oder Luftbild, soweit vorhanden.

Fotos und Luftbild nur zum Vergleich benutzt, nicht im Repository. Quellen: Orthofoto, Höhen, Gebäude und Bäume GeoSampa (Stadt São Paulo), Karte OpenStreetMap, Fotos der Stadtverwaltung, von SBT News und Mercedes.

## Streckenlinie und Höhen
- Linie, Fahrtrichtung, Startlinie und Boxenseite (links) gegen Orthofoto und Karte geprüft; L = 4.273,75 m, Ursprung −23.700937 / −46.698044.
- **Höhenprofil war bis 10,6 m falsch**, jetzt nach dem amtlichen Höhenmodell (−39,1 bis +3,8 m, rund 43 m Unterschied). Alte Bestzeiten und Geister dieser Strecke sind dadurch ungültig, eine Probefahrt steht aus.

## Sichtmessung (`sicht.js`)
Alle Bauten sind beim Fahren zu sehen, außer den Häusern im Westen (−420, 100); die blieben schlicht.

## Punktliste
- [x] Ränder und Ausläufe: `BRA_RAND`, `BRA_FLAECHE`, `BRA_FREI` aus dem abgerollten Orthofoto, kein Kies; türkise und blaue Lackfelder, Senna-Feld in Kurve 2
- [x] Randsteine blau-gelb-grün statt der falschen Farbe, Breite je Stelle gemessen (`KBR`)
- [x] Absperrungen an gemessener Lage, freie Leitplankenzüge (`BRA_ZUG`), Reifenwände
- [x] Boxengebäude mit flachem Trichterdach statt der hohen Wölbung (alter Fund „Membran zu hoch gewölbt“), Tore, Balkon mit Gästen, Kopfbau; erfundenes Fenstergeschoss entfernt
- [x] Haupttribüne mit grüner Glasfront, Betontribüne an der Zielkurve, Tribünen am Senna-S und an der Kurve vor dem See
- [x] Brücken und Startportal, Schrift
- [x] Wandbild an der langen Mauer im Infield (eigene Figuren), Zaun darauf
- [x] Membranhalle im Fahrerlager, Wasserturm, Funkmast (58 m), Betonschaft (24 m)
- [x] Bäume einzeln nach Orthofoto; See; Motorradschikane links m 3480 bis 3540
- [x] Skyline: 332 wirkliche Hochhäuser (`BRA_HOCH`) statt zufälliger; Stadtboden aus eigener Textur, nur wo Häuser stehen
- [x] Fernhänge grün mit Baumreihen statt braun
- [x] Zuschauer: 6.690 Einzelpersonen
- [x] Ladefehler keine, `FEHLER_SEITE []`, `__standWeg` leer, `__wzWeg` zweimal „Hang“ (zwei kleine Häuser am Steilhang, bewusst weggelassen)
- [x] `klippf` zuletzt 15 Meldungen (vorher 27, zwölf Büsche im Unterbau der Tribünen entfernt): 11-mal „Flimmern“ an Stoßkanten von Dächern und Brücken, ein Baum hinter der Haupttribüne, zwei Tribünensockel 2,5 und 3,4 m an der nicht sichtbaren Seite, einmal 0,2 m Boden in einer Tribüne; alle angesehen, beim Fahren nichts davon zu sehen. `klippd` vor dem Entfernen der Büsche gelaufen (27, dieselben Stellen)
- [x] `splitter.js` 0; Lochsuche im Boden 0
- [x] `tex.js`: gezeichnete Fläche von 44,8 auf 3,8 Mio. m²; Rest Banden und Schriften, einfarbige Kleinteile, Horizontring
- [x] Spielberg unverändert (Eckpunktsumme mit festem Zufall gleich), Silverstone lädt ohne Fehler (acht Blicke)

- [x] Selbstprüfung Hauptsitzung 24.12.: Erdkeil am Ende des Wandbilds (12 m zu hoch, Strahl traf einen fremden Streifen) behoben; Farbnaht zwischen schmalem Rasenstreifen und Infield behoben; Tafelrückseiten zwischen Streckenteilen entfernt; Wandbild kräftigeres Blau; `klippf` 21, alle an schon angesehenen Stoßkanten; Mappe neu

## Kosten (12 Blicke, alter und neuer Stand mit derselben Messung)
| | vorher | nachher |
|---|---|---|
| Zeichenaufrufe im Mittel | 270 | 314 |
| Dreiecke im Mittel / höchstens | 793.000 / 1,40 Mio. | 925.000 / 1,61 Mio. |
| ohne Autos: Zeichenaufrufe | 209 | 253 |
| ohne Autos: Dreiecke im Mittel / höchstens | 533.000 / 734.000 | 665.000 / 948.000 |

Rund ein Viertel mehr Dreiecke als vorher (ohne Autos); gemessen vor dem Entfernen der zwölf Büsche. Bildrate am Handy nicht geprüft.

## Offen
- [ ] Strecke nach dem Umbau nicht probegefahren (neues Höhenprofil)
- [ ] Mehr Dreiecke als vorher, am Handy prüfen
- [ ] Wandbild zeigt eigene Figuren, nicht die Gesichter des Originals
- [ ] Zwei lange Betonbauten hinter der Membranhalle, Zelttribüne, drei Schrägmasten links m 3825 bis 3855 fehlen
- [ ] Palme und weißes mehrstöckiges Haus neben dem Betonschaft fehlen
- [ ] Bäume hinter der Wandbildmauer im Foto größer
- [ ] Boden: ziegelrote Fläche rechts um m 1300, Asphalt rechts m 1760 bis 1800, weiße Linien der Servicespur rechts m 855 bis 985, Bodenschrift „São Paulo“ fehlen
- [ ] Grüne Sichtschutzplane rechts m 757 bis 955 fehlt
- [ ] Helle Mauer links m 2105 bis 2145 und 2307 bis 2347 bewusst weggelassen
- [ ] Hang im Infield um m 2000 etwas braun
- [ ] Licht nicht mit einem Foto derselben Tageszeit verglichen; Flimmern in Bewegung nicht geprüft
- [x] Selbstprüfung 24.12., zweiter Teil: alle offenen `klippf`-Stellen (m 210, 274, 290 bis 294, 306, 2464, 3538, 4258) aus Fahrersicht und Nähe angesehen, nichts sichtbar; Werbetafel hinter der 50-m-Bremstafel (m 3540) entfernt; blaue und weiße Banden vor den Reifenstapeln im S do Senna und bei Kurve 4 (`BRA_WERB`); Lackfeld Senna-S: Form am Ende bis an die Mauer geführt
- [x] Farben Lackfeld (Gelb war ocker, Blau grau) geändert und am Bild geprüft; gelber Streifen in Kurve 4 lag stellenweise unter dem Blau, behoben
- [ ] `klippf` m 912 nicht eigens angesehen, `klippd` nach diesen Änderungen nicht neu gelaufen

## Fund des Nutzers (24.12.2026)
- [x] (behoben 24.12., Bild geprüft) NF1 Senna-S, blaue Lackfläche rechts (Fahrerblick l3, m ~440 bis 480): weiße Bodenschrift aus Fahrersicht zerhackt und angeschnitten; auch l2 und l6 zeigen Bruchstücke. Ursache messen (Höhe der Schrift gegen Lack und Gelände), am vergrößerten Bild prüfen. Interlagos ist bis dahin nicht fertig.

## Nachprüfung 24.12.2026 nach dem stetigen Boden
- [x] 24 Fahrerblicke, Senna-S, „SAO PAULO“, „BRASIL“ vergrößert: glatt, keine Treppen oder Dreiecke. Gelb liegt jetzt 2,5 cm statt 1,5 cm über Blau (Grenze war fein gezahnt).
- [x] `ecken.js`: Lichtkanten m 2260 bis 2300 und 3920 bis 3980 sowie Sprünge m 4028 bis 4112 liegen hinter Kuppe, Tribüne oder Bande und sind beim Fahren nicht zu sehen.
- [x] `klippf`-Stellen m 274, 290, 514, 2464, 3212, 4080, 4248 aus Fahrersicht angesehen: nichts flimmert oder schwebt.

## Kritiker Runde 1 (24.12.): durchgefallen (5 A, 5 B, 2 C; Pixel im jeweiligen `spiel_`-Bild)
- [ ] IK1 A Braune faltige Mulde mit kantigen Dreiecken vor dem Wandbild (spiel_10 780–1230/262–300, 1200–1270/245–265; spiel_08 820–930/270–295); Hügelrand verdeckt die Gesichter unten; Foto: flache Wiese, Wand bis zum Fuß frei
- [ ] IK2 A Bäume mit langen geraden Blattstreifen (spiel_18 85–310/50–205; spiel_06 185–215/5–50): Bildtafeln von der Kante
- [ ] IK3 A Ferner Horizont braun, kahl, treppenförmig (spiel_13 165–760/218–235; spiel_16 920–1170/236–250; spiel_11 560–1280/258–275); Foto Hochhäuser und dunkelgrüner Wald
- [ ] IK4 A Häuser über dem Senna-S wie Baukasten auf kahler Kante (spiel_04 400–960/190–245; spiel_03 870–1280/190–225); Foto dicht gestaffelt, rote Ziegeldächer, Mauern, Palmen
- [ ] IK5 A Bäume: überall runde Kugelkrone in Reihe (spiel_07, 08, 16); Foto hohe, unregelmäßige, lichte Kronen, Schirme, Palmen, geschlossener Bestand
- [ ] IK6 B Wandbild: Köpfe wiederholen sich, zu klein, zu blass; Foto sieben verschiedene wandhohe Gesichter in kräftigen Farbflächen
- [ ] IK7 B Zweig durch die Leitplanke (spiel_06 310–330/300–335)
- [ ] IK8 B Farbflächen im Auslauf blass, schnurgerade, ohne Reifenspuren (spiel_07 915–1280/285–327; spiel_12 590–1280/280–430)
- [ ] IK9 B Wiesenhänge kahl und gleichmäßig (spiel_07, spiel_05); Luftbild fleckig mit trockenen und rotbraunen Stellen
- [ ] IK10 B Boxen innen wie unscharfes Graufoto, Nummern gepixelt (spiel_02 0–420/180–340; spiel_03)
- [ ] IK11 C Punktraster in der Baumkrone (spiel_11 118–200/185–245)
- [ ] IK12 C Wasserturm zu flach und blass (spiel_14 750–782/220–258); Foto tiefer blauer Trichter, Antenne
