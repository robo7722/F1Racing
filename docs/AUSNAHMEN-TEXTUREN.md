# Was weiterhin per Code entsteht (Stand 23.12.2026, gemessen auf Spielberg mit tex.js)

- Farbfelder und Schriften, darüber liegt immer der fotografierte Abrieb: Randsteine, Auslaufstreifen, Werbeplanen.
- Anzeigen, die sich ändern: Lenkraddisplay, Boxenschilder, Startnummern, Namensschilder, Karten.
- Licht und Masken: Lichthöfe, Schatten, Regenlicht, Verlaufsmasken.
- Einfarbig ohne Bild: Glas (35424b, a8c0c4), kleine Metall- und Kunststoffteile.
- Kart-Aufkleber: Schrift und Farbfelder, seit 23.12. mit fotografiertem Abrieb. Windschlieren zählen zu Licht und Masken, Nummern auf Helmen und F2-Boxenschilder zu den Anzeigen.
- Verstreute Steinchen und Halme an Belagskanten (`streu`): kleine Punkte mit weicher Maske, wie im abgenommenen Spielberg.
- Fernhorizont (`horizTex`): **keine Ausnahme mehr** (Nutzer 26.12.2026), wird auf eigene Texturen umgestellt; Umriss weiter aus echten Höhendaten.

## Messung über die umgebauten Strecken (26.12.2026, `tex.js` und `fernsicht.js`)
- **Keine Ausnahme, sondern Fehlmeldung:** `horizTex` ist bereits eine eigene Fototextur, `tex.js` meldet sie trotzdem als gezeichnet.
- **Beim Fahren nicht oder kaum zu sehen, bleibt:** Sierra (Madrid), Vulkane (Mexiko), Meer (Zandvoort), Skyline (Miami, Jeddah), ferne Berge (Barcelona, 20 von mehreren tausend Messstrahlen).
- **Licht, bleibt:** Lichtkegel der Flutlichtmasten (`softBeamMat`, 144 Eckpunkte: Katar, Bahrain), 470 ferne Lampen in Bahrain (`ffb875`).
- **Umriss in der Dämmerung, einfarbig:** ferner Horizont in Abu Dhabi (`43343a`).
- **Noch nicht gemessen (Ferne):** Spa, Ungarn, Silverstone, Monaco, Montréal, Suzuka, Interlagos, Singapur, Abu Dhabi, Nordschleife, Spielberg. Shanghai: nur Kleines. Las Vegas `ffffff:glas` geklärt 26.12.: weiße Randlinien und Lichtschein der Lampen, kein Gebäude.
