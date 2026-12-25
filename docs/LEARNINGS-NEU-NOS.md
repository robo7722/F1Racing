# Neue Learnings Nordschleife (25.12.2026)
- **Senkrechte Graswand mit Falten zwischen zwei Streckenteilen:** Beide Äste liegen nah und verschieden hoch, die Höhe springt in der Mitte (`mulde` hilft nur in einer Kurve). Muster `nosZwischen()`: Höhe von Zaun zu Zaun nach Abstand mischen, an den Enden über 60 m auslaufen. Suchen: Höhenunterschied benachbarter Bodenpunkte dort, wo der nächste Streckenpunkt wechselt.
- **Spielinstanz stirbt still beim Aufbau:** `log.txt` bleibt leer, der Zeichenprozess fehlt in `ps`: Speicher war voll. Vor dem Öffnen mindestens 5 GB frei abwarten; danach alte `probe.py` prüfen.
- **Prüfskripte in offener Strecke:** `splitter.js`, `tex.js` und `klippf.js` bauen sonst neu; `__K`, `__build` und `__race` leer vorgeben.
- **Lange Strecke, viel Wald:** Baumart und Höhe als Lauflängen im 6-m-Band ablegen (72 KB für 20 km), nicht als Liste.
- **Grasbüschel auf großen ebenen Wiesen** (Karussell innen) liegen als dunkle Bögen: dort weglassen.
- **Zuschauer an der Strecke:** Abstand zu Streckenposten halten (`trackGroup.userData.posten`).
