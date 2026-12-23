# Leistungsvergleich: vor dem Grafik-Umbau gegen grafik-modelle

Alt: `origin/main` bc5b89d. Vorher: `grafik-modelle` c5bc08a (nur vier Strecken gemessen). Jetzt: `grafik-modelle` 0a48576. Gemessen am 23.12.2026 mit `tools/pruefen/leistung.js`.

Je Strecke drei feste Stellen (2 %, 36 %, 70 % der Runde nach dem alten Stand, in allen Ständen an denselben Weltkoordinaten), Kamera 2,2 m über der Fahrbahn, 1250 × 625, volles Feld, trocken. Zahlen sind Mittelwerte der drei Stellen, andere Stellen der Runde können abweichen.

Dreiecke, Aufrufe und Texturen hängen nicht von der Auslastung des Rechners ab. **Die Bildzeit ist unter Last gemessen** (andere Testläufe liefen gleichzeitig, Median aus 7 Messreihen je Stelle) und taugt nur als grober Anhalt.

**Im Mittel über 4 Strecken:** hoch: Dreiecke +43 %, Aufrufe +1 %, Texturen +10 %, Bildzeit +76 %

## Grafik hoch

Ziel: Dreiecke höchstens 15 % über alt.

| Strecke | Dreiecke alt | vorher | jetzt | jetzt zu alt | Aufrufe alt | jetzt | | Texturen alt | jetzt | | Bildzeit alt ms | jetzt ms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spa | 630.203 | 902.422 | 803.628 | **+28 %** | 167 | 154 | -8 % | 113 | 130 | +15 % | 10,3 | 18,0 |
| Spielberg | 603.479 | 1.150.483 | 1.030.156 | **+71 %** | 189 | 203 | +7 % | 117 | 137 | +16 % | 12,1 | 15,9 |
| Barcelona | 674.232 | 979.849 | 986.467 | **+46 %** | 219 | 232 | +6 % | 156 | 161 | +3 % | 12,4 | 30,8 |
| Ungarn | 525.340 | – | offen | offen | 183 | offen |  | 121 | offen |  | 10,6 | offen |
| Zandvoort | 627.300 | – | offen | offen | 199 | offen |  | 129 | offen |  | 10,3 | offen |
| Monza | 481.594 | 727.184 | 608.437 | **+26 %** | 160 | 158 | -1 % | 115 | 123 | +7 % | 7,9 | 11,7 |
| Nordschleife | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Silverstone | 459.756 | – | offen | offen | 172 | offen |  | 132 | offen |  | 8,9 | offen |
| Monaco | 618.674 | – | offen | offen | 202 | offen |  | 157 | offen |  | 15,3 | offen |
| Las Vegas | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Singapur | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Baku | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Melbourne | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Shanghai | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Suzuka | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Bahrain | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Jeddah | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Miami | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Montréal | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Madrid | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Austin | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Mexiko | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Interlagos | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Katar | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Abu Dhabi | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |

## Grafik niedrig

Ziel: Dreiecke möglichst nicht über alt.

| Strecke | Dreiecke alt | vorher | jetzt | jetzt zu alt | Aufrufe alt | jetzt | | Texturen alt | jetzt | | Bildzeit alt ms | jetzt ms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spa | 573.445 | 723.119 | offen | +26 % (vorher) | 159 | offen |  | 113 | offen |  | 9,1 | offen |
| Spielberg | 591.653 | 1.027.858 | offen | +74 % (vorher) | 179 | offen |  | 118 | offen |  | 8,2 | offen |
| Barcelona | 614.856 | 735.193 | offen | +20 % (vorher) | 206 | offen |  | 154 | offen |  | 12,5 | offen |
| Ungarn | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Zandvoort | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Monza | 376.342 | 612.758 | offen | +63 % (vorher) | 144 | offen |  | 112 | offen |  | 8,6 | offen |
| Nordschleife | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Silverstone | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Monaco | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Las Vegas | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Singapur | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Baku | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Melbourne | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Shanghai | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Suzuka | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Bahrain | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Jeddah | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Miami | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Montréal | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Madrid | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Austin | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Mexiko | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Interlagos | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Katar | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |
| Abu Dhabi | offen | – | offen | offen | offen | offen |  | offen | offen |  | offen | offen |

## Verursacher bei mehr als 15 % Zuwachs (Grafik hoch)

Gruppen: Unterschied zu alt im Mittel der drei Stellen. Einzelnetze: höchster Wert an einer der Stellen, nur Netze, die es alt nicht unter den sechs größten gab. Schattendurchgang nicht enthalten.

- **Spa** (+28 %)
  - Gruppen: Bauten und Teile +123.712; Bäume 3D +36.378; Tafelbäume +25.818
  - Einzelnetze: Reifenstapel (784 Dreiecke je Stück) (94.080 bei -364, -1258); fernes Gelände (34.560 bei -8, -258); Netz M96084:ffffff:Bild (32.028 bei -75, -277)
- **Spielberg** (+71 %)
  - Gruppen: Bauten und Teile +301.378; Boden, Fahrbahn, Banden +56.487; Bäume 3D +36.732
  - Einzelnetze: Reifenstapel (784 Dreiecke je Stück) (232.848 bei -101, 77); Geländekacheln (122.400 bei 3966, -3876); Netz M279396:ffffff (93.132 bei 28, 177)
- **Barcelona** (+46 %)
  - Gruppen: Bauten und Teile +148.230; Bäume 3D +118.372; Boden, Fahrbahn, Banden +11.539
  - Einzelnetze: geparkte Autos (176 je Stück) (36.080 bei -575, 70); fernes Gelände (34.560 bei -277, 63); Netz M102336:ffffff (34.112 bei -10, -105)
- **Monza** (+26 %)
  - Gruppen: Bauten und Teile +126.562; Bäume 3D +34.683; Boden, Fahrbahn, Banden +20.464
  - Einzelnetze: fernes Gelände (34.560 bei 171, 204); Netz M82944:ffffff:Bild (27.648 bei 235, 149); Netz M77868:ffffff (25.956 bei 197, 108)

## Offen

- „offen“ in den Tabellen heißt: nicht gemessen. Alle vier gemessenen Strecken liegen bei Grafik hoch auf dem jetzigen Stand über dem Ziel; niedrig ist nur auf dem vorherigen Stand gemessen.
- Vorbereiteter, aber **nie im Spiel gelaufener** Umbau: `docs/grafik/leistung-offen/einzelfilter-und-netzteilung.patch` (nur Syntax geprüft, nicht in index.html). Inhalt:
  - Bäume und Büsche einzeln statt je 360-m-Kachel auswählen: der Shader verwirft 3D-Bäume ab 118 m und Büsche ab 225 m ganz, gerechnet werden sie trotzdem (Barcelona, Stelle 2: 561.608 Dreiecke 3D-Bäume).
  - Volle Reifenstapel nur bis 32 m je Element, der Rest der Kachel in der mittleren Stufe (Spielberg, Stelle 3: noch 232.848). Das kann man sehen, bitte im Bild prüfen.
  - Netze mit unter 120 Stück oder nur einer Kachel bekommen ihre Fernstufe; Stufen, die Bauteile selbst anmelden, gehen in chunkInstances nicht mehr verloren.
  - Streckenweite Einzelnetze ab 16.000 Dreiecken räumlich teilen (Spielberg: ein Netz mit 93.132).
- Prüfskript dazu: `pixelvergleich.js` im selben Ordner (Bild mit und ohne Filter). Messwerte und Tabellenskript liegen daneben; `tabelle.py` hat noch Pfade des alten Arbeitsordners.
