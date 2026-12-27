# Reifen: am Start glänzend, im Rennen rauer, ohne Streifen (27.12.2026, P24, in 3.14)

**Wunsch:** „Dazu sollen die Autoreifen am Anfang das Rennens glänzen und nur nach und nach rauer werden wie die jetzt sind. Bei rauer werden dürfen die keine streifen haben wir jetzt“, danach „Das raue sollte nur auf der Fahrfläche sein, nicht auf der Seite der Reifen“ und „Keine Bilder, wenn das korrigiert ist hochladen. Der reifen bleibt an der Seite glänzend“.

**Ursache der Streifen:** Beide Hälften von `textures/gummi.jpg` waren Rillenreihen, dazu legte `gummi()` Bänder rundum auf die Lauffläche.

**Jetzt:**
- Richtungsloses Korn aus `tools/textur/gummi_korn.py`
- Lauffläche: Verschleiß 0 (glänzend) bis 1 (matt, körnig) über die Renndistanz des Spielers
- Flanke samt Schrift: immer glänzend, ohne Korn
- Geprüft: Spielberg lädt ohne Fehler, Shader übersetzt. Nach dem letzten Umbau auf Wunsch ohne Bildprüfung; Abnahme im Spiel.
