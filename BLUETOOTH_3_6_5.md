# Camper Control 3.6.5 – Bluetooth-Korrekturen

**Voraussetzung:** ESPHome 2026.7.0 oder neuer.

## Was sich geändert hat

| Bereich | Vorher (3.6.4) | Jetzt (3.6.5) |
|---|---|---|
| Zeile antippen | Speicherplatz-Index; bei voller Liste konnte ein anderes Gerät zugeordnet werden | MAC-Adresse der angezeigten Zeile wird übernommen |
| BTHome-Parser | Paket verworfen bei Taste (0x3A), 0x15, 0x1E, 0xF0–0xF2 | Felder werden übersprungen, Temperatur/Feuchte bleiben erhalten |
| Shelly in der Liste | oft „Ohne Namen“ irgendwo in der Liste | „BTHome-Sensor“ (oder gesendeter Name), immer ganz oben |
| Liste aktualisieren | nur alle 6 s, auch nach Blättern | sofort beim Öffnen und Blättern, sonst alle 6 s |
| Scanfenster | 30 ms von 320 ms (Standard) | 150 ms von 320 ms |
| Namens-Cache (Flash) | alle Geräte, ca. 5 Einträge | nur BTHome- und zugeordnete Sensoren |
| Gerätenamen | Kürzung konnte UTF-8-Zeichen zerteilen | UTF-8-sicher, ohne Steuerzeichen |
| Logs | USB_SERIAL_JTAG (an diesem Board nicht an USB-C) | UART0 über die USB-C-Buchse, plus `diag`-Zeilen |

Unverändert: Der Tracker scannt ausschließlich passiv und wird zur Laufzeit nie gestoppt oder umgeschaltet.

## Testanleitung

1. Firmware per USB flashen und den Log geöffnet lassen (`esphome logs camper-control.yaml` oder ESPHome-Dashboard → Logs, serielle Schnittstelle).
2. Nach dem Start muss `[diag] Letzter Reset-Grund: …` erscheinen und danach jede Minute `[diag] Heap frei: …`.
3. Bluetooth-Liste öffnen: Shelly BLU H&T sollten innerhalb von etwa 1–2 Minuten oben als „BTHome-Sensor“ oder mit Namen erscheinen. Taste am Shelly drücken, um sofort ein Paket zu senden.
4. Blättern mit `<` und `>`: Die Anzeige muss sich sofort ändern.
5. Shelly zuordnen und auf der Startseite prüfen, ob Temperatur und Luftfeuchte erscheinen. Tastendruck am Shelly darf die Werte nicht mehr verschwinden lassen.
6. Gerät 10 Minuten auf der Bluetooth-Liste und 1 Stunde im Normalbetrieb laufen lassen. Die `diag`-Werte für freien Heap sollten nicht stetig sinken.

## Wenn etwas nicht stimmt

- **SuperSense verbindet schlechter als vorher:** In `esp32_ble_tracker → scan_parameters` die Zeilen `interval: 320ms` und `window: 150ms` entfernen (zurück zum Standard) und erneut testen.
- **Erneuter Hänger:** Log ab dem letzten Start sichern, insbesondere die letzten `diag`-Zeilen und den Reset-Grund nach dem Neustart.
- Die ESPHome-Warnung „GPIO19/GPIO20 is used by the USB-Serial-JTAG interface“ ist bei diesem Board erwartbar und unkritisch.

## Prüfstatus

Hauptkonfiguration und alle 16 Generatorvarianten bestehen `esphome config` mit ESPHome 2026.11.2. Eine vollständige Kompilierung und der Hardwaretest stehen noch aus.
