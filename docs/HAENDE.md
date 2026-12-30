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

## Offen
- MX-5 bei Nacht und Regen nicht eigens angesehen; grobe Hände der Kart-Gegner nur im Aufbau, nicht aus der Nähe.
- Test am Handy.
