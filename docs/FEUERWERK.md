# Feuerwerk (3.23, 27.12.2026)

Wunsch des Nutzers: „Das Feuerwerk sieht nicht mehr passend aus, erstelle neue Sprites und die sollen nicht durch Tribünen clippen“.

## Durchschneiden (behoben)
- Ursache: Die Funken flogen ohne Luftwiderstand (rund 90 m weit) ab 38 bis 80 m Höhe, also durch Tribünen, Bauten und Boden.
- Jetzt: Klasse `Feuerwerk` mit Luftwiderstand (feste Reichweite rund 30 m). `fwHoehen()` merkt sich beim Vorwärmen die höchste Kante je 20-m-Feld,
  `fwZuenden()` zündet mindestens Reichweite + Absinken darüber (bis zu 6 Orte, der mit dem niedrigsten Bau gewinnt).
- Gemessen (60 Schüsse, rund 149.000 Funkenlagen): Singapur und Las Vegas kleinster Abstand zum höchsten Bau darunter 11,3 m, keiner näher als 3 m.
  Bahrain, Jeddah, Katar nicht einzeln gemessen (gleicher Baustein).

## Immer hinter Strukturen (3.24)
Nutzer 27.12.: „Die Sprites vom Feuerwerk müssen in den Hintergrund also hinter Strukturen“. Der Shader `FW_V` gibt jedem Funken die Tiefe von 1200 m
(Himmelskugel 1500 m): alles Nähere verdeckt ihn, Lage und Größe im Bild bleiben. Am Bild geprüft in Singapur (Kugel absichtlich vor die Tribüne gesetzt).

## Neue Sprites (Go des Nutzers 27.12. „Ja“, eingeschaltet und auf `main`; Schalter `FW_NEU` in `index.html`)
- `textures/feuerwerk.png`, erzeugt mit `tools/textur/feuerwerk.py`: Funke mit Schweif (dreht sich in Flugrichtung), Glitzerstern, Blitz, Knisterfunken.
- Drei Formen: Kugel, goldene Weide, Knistern. Weniger, aber gestaltete Teilchen; kein weißes Überstrahlen mehr.
- Test am Handy offen.
