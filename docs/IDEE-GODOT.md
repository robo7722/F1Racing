# Idee: Das F1-Spiel nach Godot umziehen? (Einschätzung, 19.12.2026, Stand v3.09)

Frage: „Wir haben Rock Hero mit Godot gemacht. Würde das bei der Performance auf dem Handy helfen?“
**Nur Einschätzung aus Code und Notizen – nichts gemessen, kein Godot-Prototyp gebaut.**

## Ausgangslage
- Spiel = eine Web-App (PWA): `index.html` mit 4,8 MB, three.js (WebGL), ~1700 `THREE.`-Stellen, 98× InstancedMesh, KTX2/Basis schon im Einsatz.
- Bekannte Engpässe (siehe [[LEISTUNG-IPHONE]], [[LEISTUNG-VERGLEICH-2026-11-18]]): 200–420 Zeichenaufrufe je Bild,
  ~270 MB Texturspeicher, 147 Shader-Programme, Nachbearbeitung mit HalfFloat + MSAA, keine dynamische Auflösung.

## Was Godot bringen würde (nur als **native** App)
- Kein Browser dazwischen: Zeichenaufrufe gehen direkt an Vulkan/Metal statt WebGL → ANGLE → Metal. Größter Gewinn auf dem iPhone.
- Shader werden beim Export vorbereitet/zwischengespeichert → weniger Hänger beim ersten Rennen.
- Mehr Kontrolle über Speicher (kein Tab-Limit von iOS), echte Texturkompression (ASTC/ETC2) fest eingebaut.
- Geschätzt (nicht gemessen): grob 20–50 % mehr Spielraum bei CPU-lastigen Szenen; die GPU-Arbeit (Pixel, Licht, Nachbearbeitung) bleibt gleich teuer.

## Was dagegen spricht
- **Kompletter Neubau**: Physik, KI, Strecken, Cockpit, Wetter, Menüs, Sounds – alles in GDScript neu. Monate, nicht Tage.
- **Godot-Web-Export hilft nicht** – der läuft wieder in WebGL 2, meist sogar langsamer als three.js. Nutzen gibt es nur als APK / iOS-App.
- iPhone-App braucht Mac + Xcode + Apple-Entwicklerkonto (99 €/Jahr) bzw. TestFlight; Android-APK ist einfach (wie bei Rock Hero).
- Kein Link mehr „einfach öffnen und spielen“, Updates nicht mehr automatisch über den Service Worker.

## Empfehlung
Nicht umziehen. Erst die günstigen Schritte im bestehenden Spiel:
1. Auf dem Handy messen (Debug-Menü), was genau „schlecht“ ist – siehe Schritte in [[LEISTUNG-IPHONE]].
2. Dynamische Auflösung wieder einbauen (senkt Pixel, wenn das Handy warm wird).
3. Zeichenaufrufe weiter senken (statische Streckenteile zusammenfassen), Texturen auf Handys kleiner.
4. Falls eine App gewünscht ist: die bestehende Web-App als APK verpacken (Capacitor/TWA) – kein Leistungsgewinn, aber Vollbild/Icon.
Godot erst überlegen, wenn nach diesen Schritten das Handy immer noch klar am Limit der Zeichenaufrufe hängt.
