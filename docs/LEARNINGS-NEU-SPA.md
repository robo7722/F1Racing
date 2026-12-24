# Neue Learnings aus Spa, Kritiker Runde 11 (24.12.2026)

Zum Übernehmen in `LEARNINGS.md`.

- **`sst01()` begrenzt nicht:** immer `clamp(…, 0, 1)` davor, sonst entsteht ein Berg.
- **Nadelbäume wie Kegel:** Eintrag der Strecke in `WZ_BILD` (`wald_alpen`) schaltet auf die Fototafeln um.
- **Punktraster bei Büschen:** `schrumpfFade` statt `distFade`; der Busch wird kleiner statt gepunktet.
- **Fels wie Mauerwerk:** Normalenkarte weg, `uv.x` als Tiefe unter der Oberkante, Gras und Erde von oben einblenden, Enden über 25 bis 50 m auslaufen lassen.
- **Kies, der nirgends eingetragen ist:** Wo beide Absperrungen fehlen (`NOWALL` 3), setzte die Automatik immer Kies. Spa ist ausgenommen, andere Strecken am Luftbild prüfen.
- **Lackfläche mit Zacken:** Netz liegt stellenweise unter dem Asphalt. Von oben ansehen, Höhe mindestens `surfH` + 5,5 cm.
- **Dunkle Rückseiten:** `MeshLambertMaterial` ohne Umgebungslicht; `lam` mit `envMapIntensity` 0,6 nehmen, nicht die Farbe aufhellen.
- **Gehölzinseln:** erst sammeln, dann nur Gruppen ab drei Pflanzen setzen; einzelne Reste wirken wie Kugeln.
- **Rampen und Schrägen:** den Belag daneben nehmen und in Metern auslegen; gestreckter Beton wirkt verwaschen.
- **Luftbild Spa:** Ursprung 50.434665 / 5.968656, im Bus-Stop liegt das Spiel rund 6 m neben dem Bild.
- **Meldungen von `klippf` vollständig lesen:** `res.json` im Laufordner, das Protokoll ist gekürzt.
