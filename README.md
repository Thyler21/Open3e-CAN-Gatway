# Open3E CAN Gateway 0.3.0

## Update von 0.2.8

Einmalig open3e-loxberry-0.3.0.zip als Plugin-Update installieren. Anschließend in der Plugin-Verwaltung automatische Installation stabiler Updates wählen. Der Installer behält die vorhandene Open3E-Umgebung bei. Er ersetzt weder die Geräteerkennung noch die bestehende Konfigurationsdatei. Vor dem Update Konfiguration und Daten sichern.

## Datenpunkte

Unter Gezielte DIDs ist pro Zeile eine Adresse möglich. Kommalisten bleiben gültig. Die Abfrage 0x680.680 wird nur benötigt, wenn das Gerät sie unterstützt. Die Einstellung Originale Rohdaten ist der Standard.

## Optionaler Zählerdecoder

Nur für Anlagen mit dem geprüften 123-Byte-Layout mit Kennung 02. Die Zuordnung von Block 1 zum Netz muss an der jeweiligen Anlage überprüft werden. Nach Aktivierung und Dienstneustart wechselt das bisherige Rohdaten-Topic auf 680_EnergyMeter/Raw. Bestehende Empfänger umstellen. Unter Grid erscheinen PowerL1, PowerL2, PowerL3 und PowerTotal in W sowie EnergyImport und EnergyExport in kWh. Valid zeigt nur die formale Prüfung. Nur frische Daten mit Valid=1 verwenden. Bei abweichender Geräteerkennung kann das Originalformat bestehen bleiben. Die automatisch erzeugten Originaldateien bleiben erhalten. DID 3229 bleibt unverändert.

## Betrieb und Entwicklung

Bei bereits aktiver CAN-Schnittstelle mit passender Bitrate wird diese beim Start weiterverwendet. Bei abweichender Bitrate wird der Start abgebrochen, ohne den Bus abzuschalten. Der Neustart wurde noch nicht an realer Hardware getestet.

Das versionierte ZIP enthält den Plugin-Quellcode. Im Entwicklungsverzeichnis plugin.cfg aktualisieren, python build.py ausführen, ZIP testen und das versionierte ZIP zusammen mit release.cfg bereitstellen. Bereits veröffentlichte ZIPs unverändert lassen. Keine gerätespezifischen Dateien, Passwörter oder echten Messdaten veröffentlichen.
