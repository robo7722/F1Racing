# Neue Learnings, Katar Kritikerfunde (25.12.2026, Branch grafik-qk)

- **Gras oder Asphalt der Bodenkarte über eigenem Sand (Katar):** Das Geländeband lag deckungsgleich auf der eigenen Fläche. In Wüsten Rasen- und Asphaltkanal in `groundVar` je Strecke auf null setzen und den `customProgramCacheKey` mit ändern.
- **Schwarzer Keil hinter der Bande** ist nicht immer ein Loch: hier die Planenrückseite (`rueckGrau`) und die dunkle Schürze (`skirtM`). Mit einem Strahl prüfen, welches Netz dort liegt.
- **Ferne Masten als runde Kugeln:** `lampHalos` mit großer Reichweite (480) zeichnet den Lichthof in der Ferne größer als den Lampenrahmen. Rund 130 nehmen, den Dunst über Lichtkegel (`beamUV`, `softBeamMat`) zeigen.
- **Farbige Deckenbeleuchtung:** eine halbdurchsichtige, addierte Fläche auf Beton bleibt fast unsichtbar oder zeigt harte Kanten. Eine deckende Fläche mit gemaltem Verlauf (violett zu grau) wirkt wie auf dem Foto.
- **Lampenflächen (`kw`) unter Dachkanten** waren von unten unsichtbar, weil sie nach oben zeigten: beidseitig zeichnen oder die Reihenfolge der Ecken drehen.
- **Teamnamen an Boxen:** `TEAMS` enthält auch die Klassiker; `F1_TEAMS` nehmen und auf elf Teams begrenzen.
- **Kritik an der Feldlänge von Randsteinen** erst am Luftbild messen: Telefotos stauchen die Felder.
- **Kamera bei Strahltests:** `__view` setzt die Kamera erst beim nächsten Bild; vorher selbst aus `__camFix` setzen.
