# Werkzeuge für die Wahrzeichen (Singapur, Monaco, Baku)
Datenquelle OpenStreetMap (ODbL) über Overpass; Zwischendaten lagen im Scratchpad (`osm/`), Pfade in den Skripten sind darauf eingestellt.
- `rel.py`, `wasser.py`: Gebäude, Gebäudeteile, Wasser laden. `geo.py`: Umrechnung Länge/Breite in Spielkoordinaten. `map.py`: Kontrollkarte.
- `ex.py`, `exp*.py`: Grundrisse um den Streckenkorridor beschneiden und als `WZA_SGP`, `WZA_MC`, `WZA_BAKU` ausgeben.
- `kam.py`: Kamerastandort eines Fotos aus Bildpunkten berechnen (Ausgabe für `window.__camFix`). `cmp.py`: Foto und Spielbild nebeneinander legen.
