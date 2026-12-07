# Camper Control 3.6.3 – Bluetooth-Geraetenamen

- Normalbetrieb: passives BLE-Scanning; SuperSense-GATT und Victron/Shelly unveraendert.
- Bluetooth-Geraeteliste oder Shelly-Suche: aktives Scanning beim Oeffnen.
- Nach 30 Sekunden oder Verlassen der Seite: automatisch wieder passiv.
- Erkannten Namen mit MAC-Adresse in NVS (max. 220 Zeichen) speichern.
- Der Scanmodus gilt waehrenddessen fuer den gesamten Tracker; es gibt keine zwei parallelen Tracker.
- Geraete ohne ausgesendeten Namen bleiben als `Ohne Namen` sichtbar.
- Das sind BLE-Geraete, kein klassischer Bluetooth-Scan.

**Technischer Status:** YAML syntaktisch und IDs geprueft. ESPHome-Komplett-Build und Hardware-Test stehen aus.
