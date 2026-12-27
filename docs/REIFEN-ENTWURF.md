# Reifen: am Start glänzend, im Rennen rauer, ohne Streifen (27.12.2026, P24)

Stand: **Entwurf, wartet auf das Go des Nutzers.** Im Spiel ist noch nichts davon.

**Wunsch:** „Dazu sollen die Autoreifen am Anfang das Rennens glänzen und nur nach und nach rauer werden wie die jetzt sind. Bei rauer werden dürfen die keine streifen haben wir jetzt“

**Ursache der Streifen:** Beide Hälften von `textures/gummi.jpg` bestehen aus Rillenreihen, dazu legt der Shader `gummi()` Bänder rundum (`b1`, `gst`, Staubring an der Schulter).

**Entwurf:**
- Neues richtungsloses Korn: `python tools/textur/gummi_korn.py` (schreibt `textures/gummi.jpg`)
- Shader: `git apply docs/entwurf/reifen.patch`, danach `python tools/dateiliste.py`
- Verschleiß läuft gleichmäßig von 0 (Start, glänzend) bis 1 (Ziel, matt und körnig) über die Renndistanz des Spielers

Bilder (Spielberg, Tag): `docs/entwurf/reifen_nah.jpg`, `docs/entwurf/reifen_cockpit.jpg`
