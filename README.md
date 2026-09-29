# Open3E CAN Gateway für LoxBerry 4

Dieses Paket installiert Open3E lokal auf LoxBerry, richtet eine Python-virtuelle Umgebung ein und betreibt Open3E als `open3e-loxberry.service`.

## Voraussetzungen

- LoxBerry 4 auf Raspberry Pi oder x86 mit `systemd`
- ein vom Linux-Kernel unterstützter USB-CAN-Adapter (z. B. `gs_usb`), am Viessmann E3-CAN
- lokaler Mosquitto-Broker oder erreichbarer MQTT-Broker

## Erstinbetriebnahme

1. ZIP im LoxBerry Plugin-Management installieren.
2. Die Open3E-Seite öffnen, CAN und MQTT eintragen und speichern.
3. `System erkennen` einmal ausführen. Das sichtbare Erkennungsprotokoll zeigt den Fortschritt; dabei entsteht `devices.json` im Plugin-Datenverzeichnis. Der Vorgang dauert oft 10–20 Minuten.
4. Nach Ende der Erkennung die benötigten DIDs mit ECU-Adresse eintragen, beispielsweise `0x680.2214,0x680.2936`.
5. Den Dienst mit `Speichern und starten` starten.
6. In Loxone die MQTT-Topics über das LoxBerry MQTT Gateway verfügbar machen.

Die DID-Liste erzeugt das Open3E-Argument `-r`; sie ist nicht die Datei `@args`. Für eine Mehr-ECU-Konfiguration verlangt Open3E die vollständige Adresse wie `0x680.2214`, nicht nur `2214`. Standard-DIDs für VX3/EMCUMASTER (`0x680`) sind rein lesend vorgegeben. Der Wert `0x680.2214.DischargeLimit` kann über `open3e/cmnd` geschrieben werden. Dabei ausschließlich das Subfeld schreiben, nie das unbekannte Restfeld von DID 2214 überschreiben.

## Updates

Ein normales Plugin-/Open3E-Update behält `open3e.conf` und `devices.json` bei. Deshalb ist keine neue Systemerkennung nötig. Sie ist erst nach Änderungen an Viessmann-Firmware, ECU-Struktur, CAN-Adapter/-Bus oder zur gezielten Aktualisierung der Datenpunktdefinitionen erforderlich. Die Konfiguration wird bei einer frischen Installation durch das Installationsskript erzeugt, nicht aus dem ZIP überschrieben.

Vor jedem manuellen erneuten Scan legt das Plugin eine zeitgestempelte Sicherung von `devices.json` im Plugin-Datenverzeichnis an. Der Scan kann die aktive `devices.json` neu erzeugen; ein normales Update dagegen überschreibt sie nicht.

## Betrieb und Diagnose

```bash
systemctl status open3e-loxberry.service --no-pager
journalctl -u open3e-loxberry.service -f
ip -details link show can0
```

Der Dienst initialisiert das konfigurierte CAN-Interface beim Start mit der gewählten Bitrate. Nie eine zweite Open3E-Instanz parallel verwenden.

Das Paket verwendet bewusst keine kontinuierliche Vollsuche (`-a`), weil sie auf produktiven Viessmann-CAN-Bussen zu UDS-Timeouts führen kann.
