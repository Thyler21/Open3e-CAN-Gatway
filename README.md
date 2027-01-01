# Open3E CAN Gateway 0.3.1

## Version 0.3.1

Vor dem Löschen der alten Pluginordner kopiert preupgrade.sh die Konfiguration, devices.json und die darin genannten Gerätebeschreibungen in den temporären Installationsordner. Bei fehlenden oder ungültigen Gerätedateien bricht die Aktualisierung vor dem Löschen ab. Nach dem Kopieren prüft postroot.sh die Dateien byteweise. Die Weboberfläche blockiert das Speichern bei unlesbarer Konfiguration.

Vor dem Update die beiden Pluginordner config und data extern sichern. Die Prüfung ersetzt kein Backup bei Stromausfall oder Datenträgerfehlern. Für ein Upgrade muss die Geräteerkennung vollständig sein. Bereits verlorene Einstellungen zuerst aus einem Backup wiederherstellen. Eine fehlende Python-Umgebung wird neu installiert. Nach dem Update Dienststatus und MQTT prüfen.

## Datenpunkte

Unter Gezielte DIDs ist pro Zeile eine Adresse mÃ¶glich. Kommalisten bleiben gÃ¼ltig. Die Abfrage 0x680.680 wird nur benÃ¶tigt, wenn das GerÃ¤t sie unterstÃ¼tzt. Die Einstellung Originale Rohdaten ist der Standard.

## Optionaler ZÃ¤hlerdecoder

Nur fÃ¼r Anlagen mit dem geprÃ¼ften 123-Byte-Layout mit Kennung 02. Die Zuordnung von Block 1 zum Netz muss an der jeweiligen Anlage Ã¼berprÃ¼ft werden. Nach Aktivierung und Dienstneustart wechselt das bisherige Rohdaten-Topic auf 680_EnergyMeter/Raw. Bestehende EmpfÃ¤nger umstellen. Unter Grid erscheinen PowerL1, PowerL2, PowerL3 und PowerTotal in W sowie EnergyImport und EnergyExport in kWh. Valid zeigt nur die formale PrÃ¼fung. Nur frische Daten mit Valid=1 verwenden. Bei abweichender GerÃ¤teerkennung kann das Originalformat bestehen bleiben. Die automatisch erzeugten Originaldateien bleiben erhalten. DID 3229 bleibt unverÃ¤ndert.

## Betrieb und Entwicklung

Bei bereits aktiver CAN-Schnittstelle mit passender Bitrate wird diese beim Start weiterverwendet. Bei abweichender Bitrate wird der Start abgebrochen, ohne den Bus abzuschalten. Der Neustart wurde noch nicht an realer Hardware getestet.

Das versionierte ZIP enthÃ¤lt den Plugin-Quellcode. Im Entwicklungsverzeichnis plugin.cfg aktualisieren, python build.py ausfÃ¼hren, ZIP testen und das versionierte ZIP zusammen mit release.cfg bereitstellen. Bereits verÃ¶ffentlichte ZIPs unverÃ¤ndert lassen. Keine gerÃ¤tespezifischen Dateien, PasswÃ¶rter oder echten Messdaten verÃ¶ffentlichen.
