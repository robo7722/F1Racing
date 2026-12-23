# Leistungsvergleich: vor dem Grafik-Umbau gegen den Stand vom 23.12.2026 (Etappe 1)

Alt: `origin/main` bc5b89d. Neu: Zweig `wahrzeichen-B`. Je Strecke drei feste Stellen (2 %, 36 %, 70 % der Runde, gleiche Weltkoordinaten), Kamera 2,2 m hoch, 1250 × 625, volles Feld, trocken; Mittel der drei Stellen. Skript `tools/pruefen/leistung.js`.
Dreiecke und Aufrufe enthalten Schatten und Nachbearbeitung. Die Gegner fahren nicht in jedem Lauf gleich ins Bild; je nahem Auto schwankt eine Stelle um rund 45.000 Dreiecke. Bildzeiten sind hier nicht aufgeführt, weil andere Läufe gleichzeitig liefen; auf dem Galaxy S26 ist nichts gemessen.

| Strecke | hoch alt | hoch neu | | Aufrufe | niedrig alt | niedrig neu | | Aufrufe |
|---|---|---|---|---|---|---|---|---|
| Barcelona | 674.232 | 724.727 | +7 % | 219 → 249 | 617.664 | 608.815 | -1 % | 207 → 228 |
| Spielberg | 603.479 | 700.016 | +16 % | 189 → 233 | 589.235 | 620.562 | +5 % | 178 → 209 |
| Spa | 630.203 | 661.358 | +5 % | 167 → 178 | 574.178 | 541.149 | -6 % | 159 → 154 |
| Zandvoort | 627.300 | 666.989 | +6 % | 199 → 241 | 616.525 | 543.391 | -12 % | 185 → 204 |
| Monza | 481.594 | 485.911 | +1 % | 160 → 182 | 376.342 | 390.908 | +4 % | 144 → 159 |
| Ungarn | 525.340 | 526.208 | +0 % | 183 → 194 | 525.683 | 481.784 | -8 % | 178 → 178 |

Ziel: hoch höchstens +15 %, niedrig nicht über alt. Verfehlt: Spielberg hoch und niedrig, Monza niedrig. Die Zeichenaufrufe sind bei hoch auf allen sechs Strecken gestiegen (mehr Einzelstücke).

## Was sich geändert hat (gemeinsamer Code, wirkt auf alle Strecken)
- `nahTeile`/`nahTick`: volle Modelle nur im Umkreis der Kamera, je Stück statt je Kachel (Bäume 46 m, Palmen 75 m, Büsche und geparkte Autos 60 m, Reifenstapel 22 m und mittlere Stufe bis 60 m). Bäume und Büsche jenseits der Ausblendgrenze werden nicht gerechnet.
- `zerlege`: große feste Netze räumlich geteilt; feine Teile (unter 22 cm) ab 380 m aus.
- `chunkInstances` leert die Stufenliste nicht mehr; selbst angemeldete Fernstufen (Nordschleife) bleiben erhalten. Auf der Nordschleife nicht nachgemessen.
- Feldwege mit weniger Dreiecken und nur einem Zeichendurchgang, Fernrelief gröber.

Der Patch in `docs/grafik/leistung-offen/` ist damit inhaltlich abgelöst und wurde nicht eingespielt.

## Offen
- Übrige Strecken nicht auf diesem Stand gemessen; Zwischenwerte für Austin, Mexiko, Bahrain, Madrid und Katar in `ETAPPE-2-GOLF-AMERIKA.md`.
- Spielberg: Geländekacheln mit 7.200 statt 5.000 Dreiecken (schon im alten Stand) und das Umfeld aus Häusern.
- Bildvergleich mit und ohne Stufen an 15 Stellen (rbr, bcn, monza, zan, hun; vor den letzten Feineinstellungen): Unterschiede vor allem durch bewegte Autos; in Barcelona verlieren Reifenwände in der Ferne ihr Streifenmuster.
