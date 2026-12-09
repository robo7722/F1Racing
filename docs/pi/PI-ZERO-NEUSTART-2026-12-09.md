# Pi Zero („pihole“) – Neustart am 09.12.2026, 04:32

## Gemeldete Fehler vor dem Neustart
```
[ 50427.99] wpa_supplicant[558]: bgscan simple: Failed to enable signal strength monitoring
[ 50434.77] wpa_supplicant[558]: bgscan simple: Failed to enable signal strength monitoring
[123538.31] systemd[1]: Failed to start netzwaechter.service - Netz-Wächter.
```

## Einschätzung
- **bgscan-Meldungen (nach ca. 14 h Laufzeit): harmlos.** Der WLAN-Treiber des Pi Zero W (brcmfmac)
  unterstützt keine Signalstärke-Überwachung. `bgscan="simple:…"` in `wpa_supplicant.conf` kann
  sie deshalb nicht einschalten. Abhilfe: die `bgscan`-Zeile entfernen oder die Meldung ignorieren.
- **netzwaechter.service ist fehlgeschlagen (nach ca. 34 h 19 min Laufzeit): wahrscheinlich die eigentliche Spur.**
  Der Dienst ist ein selbst geschriebener Netz-Wächter. Typisch ist: Er prüft das Netz, das Skript endet mit Fehlercode, und dann
  folgt (absichtlich per `OnFailure=`/Skript oder durch den Hardware-Watchdog) ein Neustart.
  Ob er den Neustart ausgelöst hat oder nur ein Zeichen für einen Netzausfall war, zeigt das Journal.
- Ebenfalls prüfen: **Unterspannung**. Sie ist beim Pi Zero die häufigste Ursache für einen Neustart ohne erkennbaren Grund.

## Befehle zur Klärung (auf dem Pi ausführen)
```bash
journalctl -b -1 -u netzwaechter --no-pager -n 50   # was hat der Wächter vor dem Neustart gemacht?
systemctl cat netzwaechter                          # Skript, Timer, OnFailure/Reboot-Logik
journalctl -b -1 -p warning --no-pager | tail -40   # letzte Warnungen vor dem Neustart
last -x | head                                      # sauberer reboot oder Absturz?
vcgencmd get_throttled                              # 0x0 = ok; 0x50000/0x50005 = Unterspannung
```
(`-b -1` funktioniert nur mit dauerhaftem Journal: `/var/log/journal` muss existieren.)
