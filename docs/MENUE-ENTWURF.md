# Menü neu: Vorschlag vom 30.12.2026 (P43, noch NICHT gebaut)

Auftrag des Nutzers: „Überarbeite das komplette Design/Menüführung/Menü Logik damit es moderner und sinnvoller ist. Mache zuerst ein Vorschlag bevor du alles umbaust“. Umbau erst nach ausdrücklichem Go.

Bilder: `bilder/menue/entwurf1.jpg`, `entwurf2.jpg`, `heute.jpg`. Quelle der Entwürfe: `tools/menue/entwurf/index.html` (Seiten über `#start`, `#rennen` usw.; Schriften und Auto-Bild lagen nur im Arbeitsordner).

## Was heute stört
- Schnelles Spiel: fünf Pflichtseiten mit je einem „Weiter“, auch wenn man nur dasselbe noch einmal fahren will.
- Teams nur als kleine Zeichen ohne Namen; eigene Seite für nur zwei Fahrer, deren Karten die Autos verdecken.
- Nur sechs Strecken gleichzeitig sichtbar, kein Filter.
- Renneinstellungen auf vier Reiter verteilt, jeder fast leer.
- Fahrhilfen, Steuerung und Ideallinie an mehreren Stellen; Einstellungen mit „Fertig“ und X doppelt.
- Rot steht für Auswahl, Schmuck und Hauptaktion zugleich.
- Nach dem Rennen kein Weg zur nächsten Strecke.

## Vorschlag
1. **Start:** letztes Rennen mit einem Tipp noch einmal; darunter Rennen, Zeitfahren, Karriere, F1 Hub. Einstellungen immer oben rechts.
2. **Rennen:** eine Übersicht statt fünf Seiten. Geändert wird nur, was man ändern will. Das Spiel merkt sich alles.
3. **Auto und Fahrer** auf einer Seite, Klassen oben.
4. **Strecke:** Raster mit Umriss und Filter.
5. **Rennen einstellen:** alles auf einer Seite.
6. **Einstellungen:** Seitenleiste, gelten sofort, nur ein Zurück.
7. **Pause:** große Aktionen links, das Häufigste rechts.
8. **Ergebnis:** Menü, Nochmal, Nächste Strecke.
9. Regeln: Rot nur für die eine Hauptaktion, Weiß für „ausgewählt“, keine Ziffern an den Schritten, alles eckig wie bisher.

Neu als Funktion (gibt es heute nicht): letztes Rennen wiederholen, Streckenfilter (Zuletzt, Favoriten, Stadt, Nacht), Schnell ändern in der Pause, Nächste Strecke.

## Wo jede heutige Option hinkommt (nichts entfällt still)
| Heute | Neu |
|---|---|
| Renndauer, Startplatz, Wetter, Schwierigkeit, Ideallinie, Auto-Gas, Bremsassistent | Rennen einstellen |
| Neigen/Touch, Neigung umkehren, Horizont, Touch-Tasten, Kalibrieren, Tastatur/Controller | Einstellungen, Steuerung (Neigen/Touch zusätzlich in der Pause) |
| Grafikstufe, 60 Bilder, Zeitfilter der Klassiker, Bildrate | Einstellungen, Bild (Grafikstufe zusätzlich in der Pause) |
| Musik, Motor, Effekte, Nächstes Lied, Standard | Einstellungen, Ton (und Pause) |
| Sprache, Mitwirkende, Debug-Menü | Einstellungen, Allgemein |
| Strecken laden, RONE Racing, Nordschleife | Einstellungen, Zusatzinhalte |
| Export, Import, Karriere zurücksetzen | Einstellungen, Spielstand |
| Balken Fahrer-Tempo und Auto, Helm | Auto und Fahrer (im Entwurf noch nicht gezeichnet) |
| Vor/hinter dir am Startplatz | neben dem Startplatz (im Entwurf nur der Vordermann) |

## Noch nicht entworfen
Karriere (Name, Klassen, Saison), F1 Hub, Hochformat. Sie bekämen dieselben Bausteine; der Hub zuerst kürzer (Tabelle, letztes und nächstes Rennen) mit „Alle anzeigen“, technische Statuszeile weg. Eigenes Bild dazu vor deren Umbau.

## Reihenfolge nach dem Go
Start und Rennübersicht, dann Auto/Strecke/Einstellen, dann Einstellungen/Pause/Ergebnis, zuletzt Karriere und Hub. Je Schritt `tools/menue/pruefen.js`, Deutsch und Englisch.
