# Arbeitsregeln für Claude

- **Sprache:** Immer Deutsch – auch kurze Zwischenmeldungen während der Arbeit, Statusnotizen und Rückfragen. Code-Kommentare und Commit-Nachrichten ebenfalls Deutsch.
- **Git:** Fertige Änderungen immer auch direkt auf `main` pushen (Anweisung vom 15.11.2026), zusätzlich zum Arbeits-Branch der Sitzung. Kein Pull Request nötig. Vorher `origin/main` holen und ggf. mergen; bei gleicher Versionsnummer aus einer parallelen Sitzung die Version erhöhen.
- **Notizen:** Vor jeder Antwort in `docs/` nachsehen, ob es schon Notizen gibt. Erarbeitete Skripte, Analysen und Ideen als Notiz im passenden Ordner unter `docs/` (bzw. `tools/`) speichern.
- **Design-Fragen:** Bei allem, was Aussehen/UI/Gestaltung betrifft, zuerst einen Entwurf (Bild) zur Abnahme schicken und erst nach dem ausdrücklichen Go des Nutzers einbauen (Anweisung vom 18.11.2026). Reine Fehlerbehebungen ohne Gestaltungsfrage sind davon nicht betroffen.
- **ElevenLabs-Credits (kostet echtes Geld):**
  - Vor JEDER Erzeugung den Kontostand prüfen und dem Nutzer die geschätzten Kosten nennen; bei mehr als ~200 Credits vorher fragen.
  - Bevorzugt über die Arbeitsfläche (Flows) erzeugen, vorher `estimate_only`. Die direkte API (`POST /v1/sound-generation`, `tools/sounds/erzeugen.py`) kostet ≈ 100 Credits je Sekunde Ton (≈ 30× teurer) – nur mit `--budget` (Skript bricht sonst ab).
  - Nach jedem Lauf den tatsächlichen Verbrauch nachmessen und nur gemessene Zahlen nennen (Schätzungen als solche kennzeichnen).
  - Vorfall 15.11.2026: ~22.300 Credits in einer Sitzung über die API verbraucht, weil der Preis nicht geprüft wurde (siehe docs/SOUNDS.md, v2.03).
- **Nichts darf ineinander klippen (Anweisung vom 22.12.2026):** Bauteile, Texturen und Objekte dürfen sich nicht sichtbar durchdringen, flimmern, verschoben liegen oder Lücken zeigen. Anschlüsse zwischen Bauteilen werden ausgespart oder mit einem sauberen Übergang modelliert.
  - Nach jeder Änderung an Modellen, Texturen oder Platzierung die Prüfung laufen lassen (`qc/klipp.js`, Aufruf steht im Kopf der Datei) UND die Anschlussstellen aus der Nähe ansehen; ein Skript allein findet nicht alles.
  - Jeder Fund wird korrigiert, bevor etwas als fertig gilt.
- **Wahrzeichen und Gebäude am Streckenrand (Anweisung vom 22.12.2026):** Alle Wahrzeichen aller Strecken nach Fotos der Originale modellieren, am heutigen Standort; Abhakliste in `docs/WAHRZEICHEN.md`. Neue Modelle erst aus der Nähe mit dem Foto vergleichen, dann aus Fahrersicht und von der Seite. Die Sphere in Las Vegas bleibt unverändert.
- **Bauten sitzen im Gelände (Anweisung vom 22.12.2026):** Tribünen und Gebäude liegen rundum so auf dem Boden wie in echt; keine Seite steht meterhoch auf einer Wand, die es nicht gibt. Lage, Form, Dach, Blickrichtung und Hang an Luftbild und Foto ablesen, nicht schätzen; notfalls das Gelände mit formen. `qc/klipp.js` meldet Boden in Stufen, schwebende Tribünen und zu hohe Sockel.
- **Unabhängiger Kritiker (Anweisung vom 22.12.2026):** Bevor der Nutzer ein Bild eines neuen Modells bekommt, prüft es der Agent `modell-kritiker` (`.claude/agents/modell-kritiker.md`). Er bekommt nur Originalfoto(s) und Spielbild(er) aus möglichst gleichem Blickwinkel, keine Erklärungen. A-Funde werden vor dem Zeigen behoben; was offen bleibt, wird dem Nutzer ehrlich dazugeschrieben.
