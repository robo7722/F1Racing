# Grafik-Umbau (Branch `grafik-modelle`) – Stand 22.12.2026

Nichts davon ist live. Auf `main` erst nach ausdrücklichem Go.

## Zuletzt fertig
- **Lenkrad:** ein durchgehendes Netz aus dem Umriss der Fotovorlage (`tools/lenkrad/bau_lenkrad.py` → `lenkrad.bin`), Maßstab 5320 Fotopunkte je Meter für Körper, Knöpfe und Textur. Geprüft in Barcelona, ohne Seitenfehler. Die Kollisionsprüfung `check_lenkrad.py` kennt den neuen Körper noch nicht.
- **Reifen:** glatt am Start, werden über die Renndistanz rauer (`GUMMI.w`, rein optisch, für alle Autos gleich; das Spiel hat keinen Reifenverschleiß und keine Boxenstopps).
- **Banden:** Pfosten hinter der Bande, Tafelstöße am Pfostenraster, gemischt mit blanker Leitplanke.
- **Boxengasse:** nur die Garagenfront ist neu; Gebäudekörper, Lage und Dach sind unverändert (alt/neu verglichen: Monza, Suzuka, Bahrain, Melbourne).

## Offen (Reihenfolge)
1. Boxengebäude mit Fotos der echten Strecken abgleichen: Farben, Obergeschoss, Dach. Baukörper NICHT umbauen, damit Texturen passen (Vorgabe). Brauchbare Commons-Fotos gefunden für Singapur, Austin, Mexiko, Montreal, Spa.
2. Gebäude plastischer (Laibungen, Läden, Gesimse), Glasfassaden mit `turm.jpg`.
3. Übrige gezeichnete Texturen: Horizont, Berge, Wasser, Asphalt, Wahrzeichen.
4. Farben und Licht angleichen, Autolack mit Klarlack und Spiegelung.
5. Hände und Daumen neu modellieren, passend zu Griff und Quersteg.
6. Alle Strecken, Positionen (Yas klären), Leistung alt/neu, Handyformat, Nacht, Regen.
7. `sw.js` (alle neuen Texturen in die Liste) und Version, Vault-Notiz, Vergleichsbilder, Freigabe.
