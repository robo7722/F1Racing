# Hände und Handschuhe an allen Lenkrädern (P42, 30.12.2026)

Auftrag: „Verbessere Die Hände bei allen Lenkräder.“ Vorbild für Form, Nähte und Klettband: Produktfoto eines Rennhandschuhs (Alpinestars Tech-1 ZX). Keine echten Markenzeichen auf den Handschuhen.

## Aufbau
- `tools/fahrer/hand_feld.py` rechnet die Hand als Abstandsfeld (Mittelhand, vier Finger, Daumen, Ballen, Stulpe, weich verbunden) und schreibt sie in `f1fahrer.bin` (F1, F2, Klassiker), `kartfahrer.bin` (Region 3 grob für alle Karts, Region 4 fein nur für das eigene) und `hand_rund.bin` (MX-5). Danach `tools/klassiker/sicht_uebertragen.py` und `python3 tools/dateiliste.py`.
- 5.027 Punkte und 9.880 Dreiecke je Hand. Farben, Nähte, Klettband und Leder entstehen im Shader aus der Teamfarbe; Lotus und Ferrari 312 tragen braunes Leder, der MX-5 dunkles.
- Der gerade Griff von F1 und F2 wird aus dem Feld ausgespart (`gerade`), sonst steckt der Handballen 5 mm im Griff.

## Geprüft
- Tag geradeaus und mit starkem Einschlag: alle Klassiker, F1, F2, Kart, MX-5. Nacht: F1, MP4/4, Kart, F2. Regen: F1, Ferrari 312. Rennlauf wie beim Spieler (`--frei`): F1, MP4/4, Kart, MX-5.
- Abstand Handschuh zum Griff bei allen Einschlägen: F1 mindestens 1,6 mm, F2 1,2 mm (vorher −4,8 und −5,3 mm). Gemessen mit `tools/lenkrad/check_lenkrad.py`.
- Last gegen 3.29, Cockpitansicht am Red Bull Ring (Aufrufe / tausend Dreiecke): F1 374/1691 gegen 357/1651 (TV-Ansicht 374/1692 gegen 373/1696), MP4/4 371/1586 gegen 368/1588, MX-5 391/1737 gegen 394/1757, Kart 449/1117 gegen 445/1061. Kleine Unterschiede schwanken von Lauf zu Lauf.
- Download zusammen rund 1,6 MB größer (`f1fahrer.bin` 1,1 auf 1,7 MB, `kartfahrer.bin` 0,5 auf 1,3 MB, neu `hand_rund.bin` 0,16 MB).

## Zweite Runde (P42b, „Die Hände clippen noch.“)
- Vorher war nur der Griffabstand von F1 und F2 gemessen. Jetzt wird jede Hand gegen das wirkliche Lenkradnetz gerechnet: `tools/lenkrad/hand_klipp.py`, bei 0, 0,6 und 1 Einschlag, alle zehn Lenkräder.
- Behoben: Finger in Speichen, Knöpfen und Kranz, leere Stulpe bei Einschlag, Unterarm folgt der Hand (MX-5), F1/F2 zeigen am Anschlag 40° statt 55° (nur Darstellung, Physik gleich).
- Nachts lief eine Punktlinie um dunkle Hand- und Ärmelkanten (Streiflicht auf dem Stoffrelief): Relief und Direktlicht laufen genau am Umriss aus, Schlüssel `kartFahrer28`.
- Angesehen: Tag alle zehn bei 0 und vollem Einschlag; Regen F1, MP4/4, F2004, F2; Nacht F1, Lotus, RB8, F2, MX-5; `--frei` F1, F2, MX-5. Last wie zuvor (F1 374/1691, MP4/4 370/1586, MX-5 390/1737, Kart 449/1117).
- Belassen, weil außerhalb des Bildes: Ärmel berührt den Schoß bei MP4/4 und F2004.

## Offen
- Grobe Hände der Kart-Gegner nur im Aufbau, nicht aus der Nähe. MX-5 bei Regen nicht eigens angesehen.
- Test am Handy.

Bilder vom Endstand 30.12.2026, gerade und voll eingeschlagen: `bilder/haende_1.jpg` (F1, F2, RB8, MX-5, Kart), `bilder/haende_2.jpg` (Lotus, Ferrari 312, MP4/4, MP4/13, F2004). Abstand Handschuh zum Griff: F1 1,6 mm, F2 1,1 mm.
