# Neue Lehren aus Madrid, Restarbeiten (26.12.2026)

- **Bremstafeln als Maßstab:** Steht auf dem Foto die Tafel 100 neben einem Bauwerk, muss sie es im Spiel auch. In Madrid saßen die Tafeln 42 m zu früh; dadurch war auch der Kamerastandort der Mappe falsch und die Bildwand schien zu fehlen.
- **Fehlt ein Bauwerk im Mappenbild,** zuerst von oben auf den Weltpunkt sehen (`mad_wv`) und dann den Kamerastandort prüfen, erst zuletzt am Bau ändern.
- **Tunnel nach Foto von außen abgedunkelt war innen unfahrbar schwarz:** Die Abdunklung hängt jetzt von der Lage der Kamera ab. Tunnel immer auch von innen ansehen.
- **Klipp-Meldungen vor dem Ansehen sortieren:** Strahl aus Fahrerposition auf jede Stelle, das Gelände als Verdecker mitzählen. Aus 112 Stellen wurden 14.
- **Schachbrettdach** als Textur, nicht aus Stäben; Stäbe wirken aus der Ferne wie Drahtgeflecht.
- **Große Lackfläche** als eine Zeichnung unter das Randband legen, sonst sticht sie durch.
- **Werkstoffname doppelt belegt** (`M.zg`): Der zweite Bau bekommt still den Werkstoff des ersten. Vor `M.x ||=` nach dem Namen suchen.
- **`inBld` gibt es im Bautenblock nicht;** der Aufbau bricht dort ab.
- **Leistung mit derselben Messung vergleichen:** `leistung.js` ergab 375 Aufrufe, die Messung mit und ohne Autos 342; beide setzen Autos und Kamera verschieden.
