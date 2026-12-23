# Leistungsvergleich: vor dem Grafik-Umbau gegen grafik-modelle

Alt: `origin/main` bc5b89d. Neu: `grafik-modelle` c5bc08a. Gemessen am 23.12.2026, Skript `tools/pruefen/leistung.js`.

Je Strecke drei feste Stellen (2 %, 36 %, 70 % der Runde nach dem alten Stand, im neuen Stand an denselben Weltkoordinaten), Kamera 2,2 m über der Fahrbahn, Auflösung 1250 × 625, volles Feld, trocken. Zahlen sind Mittelwerte der drei Stellen.
**Dreiecke, Aufrufe und Texturen** sind verlässlich. **Die Bildzeit ist unter Last gemessen** (andere Testläufe liefen gleichzeitig, Surface mit ARM-Grafik, Median aus 7 Messreihen je Stelle) und nur ein grober Anhalt.
„Dreiecke“ und „Aufrufe“ enthalten auch Schatten und Nachbearbeitung.

**Im Mittel über alle gemessenen Strecken:** hoch: Dreiecke +58 %, Aufrufe +2 %, Texturen +9 %, Bildzeit +65 %; niedrig: Dreiecke +46 %, Aufrufe +3 %, Texturen +10 %, Bildzeit +19 %

## Grafik hoch

| Strecke | Dreiecke alt | neu | | Aufrufe alt | neu | | Texturen alt | neu | | Bildzeit alt ms | neu ms | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spa | 630.203 | 902.422 | +43 % | 167 | 160 | -4 % | 113 | 129 | +14 % | 10,3 | 13,5 | +31 % |
| Spielberg | 603.479 | 1.150.483 | +91 % | 189 | 202 | +7 % | 117 | 132 | +13 % | 12,1 | 27,3 | +126 % |
| Barcelona | 674.232 | 979.849 | +45 % | 219 | 225 | +3 % | 156 | 157 | +0 % | 12,4 | 20,9 | +69 % |
| Monza | 481.594 | 727.184 | +51 % | 160 | 161 | +0 % | 115 | 123 | +7 % | 7,9 | 10,8 | +36 % |

## Grafik niedrig

| Strecke | Dreiecke alt | neu | | Aufrufe alt | neu | | Texturen alt | neu | | Bildzeit alt ms | neu ms | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spa | 573.445 | 723.119 | +26 % | 159 | 150 | -6 % | 113 | 131 | +16 % | 9,1 | 10,2 | +13 % |
| Spielberg | 591.653 | 1.027.858 | +74 % | 179 | 199 | +11 % | 118 | 133 | +13 % | 8,2 | 13,8 | +68 % |
| Barcelona | 614.856 | 735.193 | +20 % | 206 | 214 | +4 % | 154 | 160 | +4 % | 12,5 | 12,0 | -4 % |
| Monza | 376.342 | 612.758 | +63 % | 144 | 147 | +2 % | 112 | 121 | +8 % | 8,6 | 8,4 | -2 % |

## Verursacher bei mehr als 15 % Zuwachs (Grafik hoch)

Mittel der drei Stellen, nur sichtbare Netze ohne Schattendurchgang. „Größte neue Einzelnetze“: Eckenzahl und Farbe des Netzes, Mitte in Spielkoordinaten.

- **Spa** (Dreiecke +43 %, Aufrufe -4 %)
  - Dreiecke: Bauten und Teile +167.093; Autos. Himmel. Sonstiges +41.068; Bäume 3D +35.953
  - Aufrufe: Bauten und Teile +9; Autos, Himmel, Sonstiges +5
  - größte neue Einzelnetze: Reifenstapel (1.168 Dreiecke je Stück) (140.160 Dreiecke bei -364, -1258; Bauten und Teile); fernes Gelände (34.560 Dreiecke bei -8, -258; Bauten und Teile); geparkte Autos (176 je Stück) (33.088 Dreiecke bei -687, -1653; Bauten und Teile)
- **Spielberg** (Dreiecke +91 %, Aufrufe +7 %)
  - Dreiecke: Bauten und Teile +426.042; Boden. Fahrbahn. Banden +56.249; Bäume 3D +32.130
  - Aufrufe: Bauten und Teile +16; Boden, Fahrbahn, Banden +10
  - größte neue Einzelnetze: Reifenstapel (1.168 Dreiecke je Stück) (505.744 Dreiecke bei -364, -347; Bauten und Teile); Geländekacheln (122.400 Dreiecke bei -3915, -2300; Boden, Fahrbahn, Banden); geparkte Autos (176 je Stück) (108.240 Dreiecke bei -336, 781; Bauten und Teile)
- **Barcelona** (Dreiecke +45 %, Aufrufe +3 %)
  - Dreiecke: Bauten und Teile +160.384; Bäume 3D +107.243; Boden. Fahrbahn. Banden +10.337
  - Aufrufe: Fassadenhäuser +23; Boden, Fahrbahn, Banden +5
  - größte neue Einzelnetze: geparkte Autos (176 je Stück) (112.816 Dreiecke bei -575, 70; Bauten und Teile); fernes Gelände (34.560 Dreiecke bei -277, 63; Bauten und Teile); Netz M102336:ffffff (34.112 Dreiecke bei -10, -105; Bauten und Teile)
- **Monza** (Dreiecke +51 %, Aufrufe +0 %)
  - Dreiecke: Bauten und Teile +224.769; Bäume 3D +38.991; Boden. Fahrbahn. Banden +19.896
  - Aufrufe: Bauten und Teile +13; Boden, Fahrbahn, Banden +3
  - größte neue Einzelnetze: Reifenstapel (1.168 Dreiecke je Stück) (167.024 Dreiecke bei 639, -875; Bauten und Teile); geparkte Autos (176 je Stück) (131.296 Dreiecke bei -834, -195; Bauten und Teile); fernes Gelände (34.560 Dreiecke bei 171, 204; Bauten und Teile)
