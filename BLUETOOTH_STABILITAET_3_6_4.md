# Camper Control 3.6.4 – Stabilitaetsfix

## 3.6.4 – Bluetooth-Stabilitaetsmodus (2026-12-07)

- **Absturzverdacht:** 3.6.3 stoppte und startete den ESP32-BLE-Tracker beim Oeffnen und Verlassen der Bluetooth-Geräteliste.
- **Sicherheitsfix:** aktiven Scan und dessen Laufzeit-Umschaltung vorlaeufig ausgeschaltet. Normalbetrieb, Liste und Shelly-Zuordnung verwenden durchgaengig den passiven Scan.
- **LVGL-Entlastung:** die BLE-Liste wird alle **6 Sekunden** statt alle 2 Sekunden neu gezeichnet.
- Namen aus BLE-Werbesignalen und bereits gespeicherte Namen bleiben verfuegbar. Namen aus Scan-Responses, die einen aktiven Scan erfordern, koennen fehlen.
- SuperSense-GATT-Startsequenz, Victron-Empfang, Shelly-Messwerte und die 16 Generatorvarianten bleiben im Code vorhanden.
- Das ist eine **vorsichtige Stabilitaetsfassung**, keine nachgewiesene Hardware-Reparatur. USB-Logs bei einem weiteren Hänger benoetigt.

**Testanleitung:** Nach USB-Flash den BLE-Bildschirm erst 1 Minute, dann 10 Minuten beobachten. Wenn das Geraet dennoch haengt, USB-Log und ESPHome-Version sichern und die bisherige stabile Firmware wiederherstellen.
