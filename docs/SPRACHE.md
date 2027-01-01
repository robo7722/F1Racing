# Sprache Deutsch / Englisch (W4, seit 3.28, 30.12.2026)

- **Umschalten:** Einstellungen, Reiter Extras, „Sprache / Language“. Speichert `S.lang` und lädt das Spiel neu. Vorgabe bleibt Deutsch.
- **Aufbau:** `sprache.js` wird nur bei Englisch geladen und übersetzt an der Ausgabe (Texte und Beschriftungen der Oberfläche). Der deutsche Quelltext bleibt die Vorlage, Deutsch läuft ohne jeden Zusatzaufwand.
  - `D`: feste Texte. `M`: Muster mit Zahlen oder Namen. Texte mit „ · “ werden in Teile zerlegt.
  - Zahlen mit Einheit bekommen einen Punkt statt des Kommas.
- **Neuer deutscher Text im Spiel:** Eintrag in `D` oder `M` ergänzen, sonst erscheint er auf Englisch deutsch.
- **Nicht vom Übersetzer erreichbar:** Text in CSS (`content`) und Text auf Zeichenflächen (`fillText`). CSS-Wörter stehen am Ende von `sprache.js`, bei `fillText` direkt nach `S.lang` unterscheiden.
- **Prüfen:** `node tools/menue/pruefen.js <ordner> 740x360 --en` nimmt 29 Bildschirme auf und schreibt nicht übersetzte Texte nach `offen.json`. Eigennamen stehen dort zu Recht.
- **Bleibt deutsch:** Schlagzeilen im F1 Hub, weil sie aus deutschen Nachrichtenquellen kommen. Schrift auf Banden ist unverändert.
- **Stand der Prüfung 30.12.2026:** 29 Bildschirme bei 740 × 360 und 1280 × 720, keine Seitenfehler, kein neuer Überlauf gegenüber Deutsch, Umschalten in beide Richtungen getestet. Offen: Test am Handy.

## Neues Menü (3.31)
- Texte des neuen Menüs stehen in `sprache.js` zwischen `// neues Menü (3.31)` und `// Ende neues Menü`: `D2` (feste Texte) und `M2` (Muster).
- Gleich lautende Wörter mit zwei Bedeutungen: Der Reiter „Fahrer“ der Fahrer-WM trägt ein unsichtbares Zeichen (`\u200b`), damit er „Drivers“ heißt und nicht „Driver“. Gilt auch für den Reiter im F1 Hub (`hbNav`). Texte des Studio-Menüs stehen in `D3`.
- Prüfen: `node tools/menue/pruefen.js <ordner> --en`; `offen.json` listet alles ohne Übersetzung. Übrig bleiben dürfen nur Eigennamen, gleich lautende Wörter und die Schlagzeilen im Hub.
