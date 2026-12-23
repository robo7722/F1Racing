# Übergabe an die Cloud-Sitzung (23.12.2026)

Der Nutzer will ab jetzt nur noch in der Cloud weiterarbeiten, damit sein Surface nicht dauernd laufen muss
(„schreibe dann am Ende eine Übergabe und starte automatisch eine Cloud-Sitzung und mache dort automatisch weiter“).

## Zuerst lesen
`CLAUDE.md` (alle Regeln), `docs/LEARNINGS.md`, Selbstprüfliste am Ende von `docs/STRECKEN-ANLEITUNG.md`, `docs/UEBERSICHT.md`, Ende von `docs/ARBEITSSTAND.md`, `docs/KRITIK-OFFEN.md`.

## Stand
- Arbeits-Branch `grafik-modelle`. Online auf `main`: 3.10 (Spielberg). Auf dem Branch: **3.11**, geprüft, noch nicht auf `main`.
- 3.11 enthält das neue Regenaussehen mit Tropfen auf der Kamera. Das ist eine Gestaltungsfrage: **erst nach ausdrücklichem Go des Nutzers auf `main`.** Vorschaubild hat er am 23.12. gegen 17:40 bekommen, noch keine Antwort.
- Nach dem Go: `origin/main` holen, `python tools/dateiliste.py`, Version in `index.html` (`VERSION`) und `sw.js` (`CACHE`) prüfen, `git push origin HEAD:main`, danach online nachsehen (`sw.js` auf der Spielseite).

## Danach (Freigabe des Nutzers liegt vor: „Wir können nach diesem Standard alle anderen Strecken einbauen“)
1. Je Strecke nach Spielberg-Standard, eine nach der anderen: Barcelona, Spa, Zandvoort, Monza, Ungarn, dann die übrigen. Offene Funde je Strecke in `docs/KRITIK-OFFEN.md` und `docs/KRITIK-<Strecke>.md`.
2. Branches `wahrzeichen-A` (Monaco, Singapur, Baku) und `wahrzeichen-C` (Silverstone, China, Montreal, Suzuka, Melbourne, Brasilien) sind noch nicht übernommen; Übergaben liegen dort unter `docs/UEBERGABE-*.md`. Werkzeug für Konflikte: `tools/pruefen/konflikte.py`, Bodenkarten: `tools/gelaende/boden_mischen.py`.
3. Ganz am Ende gründlicher Leistungslauf. Flüssigkeit kann nur der Nutzer am Handy beurteilen.
- Reifenspuren auf der Ideallinie, Bergbewuchs, `crowdEinzeln`, `hangNetz`: gemeinsame Bausteine, keine Sonderlösungen.

## Grenzen
- Wochenlimit: ab 50 % aufhören, committen, Bescheid geben. Gemessen 23.12., 18:03: 21 %. Vor jeder Strecke und jedem Kritikerlauf nachsehen, soweit die Cloud das anzeigt; sonst sparsam bleiben und es dem Nutzer sagen.
- Ein Bot gleichzeitig. Nichts auf `main` ohne ausdrückliches Go. Commits auf dem Arbeits-Branch nach jedem Teilschritt pushen.
- ElevenLabs für Texturen: Ausnahme in `CLAUDE.md`. Das Repository ist öffentlich: keine persönlichen Angaben, keine Schlüssel.

## Prüfen in der Cloud (Linux)
- Browser: Chromium, z. B. `npx playwright install chromium`; wird automatisch gefunden (oder `F1BROWSER=<Pfad>`). Python 3 genügt, für Bildblätter Pillow.
- Ist `cdn.jsdelivr.net` gesperrt: `npm pack three@0.160.0`, außerhalb des Projekts entpacken, `F1THREE=<Ordner>/package` setzen.
- Lauf: `V="window.__W='heavy';" JS=nan.js bash tools/pruefen/lauf.sh rbr 9200`, Bilder unter `qc-reports/lauf/<strecke>/`. Je Lauf ein freier Port. Ohne Grafikkarte zeichnet Software: langsam, Bilder brauchbar, **Millisekunden wertlos**. Gemessen am Surface mit Software-Zeichner: Streckenaufbau Spielberg 82 s, `shf.js` war nach 115 s noch nicht fertig, also Zeitlimit von mindestens 5 Minuten geben und im Hintergrund laufen lassen. Diese Umgebung ist unter Linux noch nicht erprobt: als Erstes ein Probelauf mit `JS=shf.js … rbr`.
- Wichtigste Skripte: `shf.js` (Shaderfehler; nach JEDER Änderung an gemeinsamen Shadern auf allen Strecken), `nan.js` (ungültige Bildpunkte, `__W` heavy/light/dry), `klippf.js` (Überschneidungen), `carv.js` (Autos aus Spielkameras, `__CV`, `__WX`), `stelle.js` (Streckenstellen, `__ST`), `innen.js` (Spielberg Kurve 1), `sicht.js` (was sieht man beim Fahren), `leistung.js`, `trib.js`.
- `bash tools/pruefen/pruef.sh /tmp/chk.mjs` prüft die Syntax. `python tools/pruefen/swtest.py <Projektordner> <Port>` prüft den Dateispeicher (nur Windows/Edge).
- `run.sh`, `lauf2.sh`, `mb.sh`, `blatt.py`, `hol.py` haben feste Pfade des Surface und laufen nur dort.
- Kritiker: Auftragstext `tools/pruefen/modell-kritiker.md` (auf dem Surface als Agent `modell-kritiker`); er bekommt nur Fotos und Spielbilder.
