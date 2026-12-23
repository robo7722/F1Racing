# Las Vegas Strip (Neubau 22.12.2026, Zweig wahrzeichen-E)

- **Lage:** Alle Bauten stehen auf OSM-Grundrissen. Einpassung an der Rennstreckenlinie: Median 1,4 m, 90 % unter 2,8 m, Maßstab 1,008 (`tools/gelaende/vegas_karte.py`). Die alten Daten lagen bis 8 m daneben. Falsch waren vorher: Ballon (175 m daneben, 66 statt 46 m hoch), Campanile (115 m daneben), Cosmopolitan (dritter Turm war nur der Sockel), Bellagio-Hauptbau fehlte ganz.
- **Daten:** `OSM_VEGAS = [[Art, Höhe, Grundriss], …]`; Arten: Türme (`BAU`), Sockelbauten `s_…` (`SOCK`), `f` Nachbarhäuser. Neu erzeugen: `vegas_holen.py`, `vegas_relationen.py`, `vegas_bauten.py`; Luftbildkontrolle `vegas_luftbild.py x z R zoom ziel.jpg`.
- **Fassaden:** ein Material für alles (ein Zeichenaufruf). Kennwerte je Fassadenart mit `sp(name, {…})`: Achse, Geschoss, Fenster, Anteil heller Zimmer, Strahler von unten/oben, Farbe. `foto: 1–4` legt die Kacheln aus `textures/wz_vegas.jpg` auf; helle Zimmer sind Ausschnitte aus `textures/wz_nacht.jpg` (Hotelblatt unten links, 16 helle Fenster).
- **Leuchtschriften:** `wort()` (Umrisse der freien Schrift DejaVu, `VEGAS_SCHRIFT`, erzeugt mit `vegas_schrift.py`), `schreib()` (Handschriften als Neonröhren: Wynn, Encore, Paris, Flamingo).
- **Straße:** Gehweg, Kandelaber, Palmen (`TRK.palmZ`), Hecken, Leuchtpylone (`NP`), LED-Wände (`led()`, Muster im Shader).
- **Stadt dahinter:** eigener Lichterteppich und dunkle Quader statt Zufallshäusern (`cityMul: 0`).
