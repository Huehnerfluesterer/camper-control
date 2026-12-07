# Prüfumfang 3.6.10

- Hauptkonfiguration `firmware/camper-control.yaml` und alle 16 im Einrichtungsassistenten eingebetteten Varianten mit `esphome config` (ESPHome 2026.11.2) geprüft: keine Fehler. Schriftarten wurden dabei lokal ersetzt, da der Prüfrechner Google Fonts nicht erreichte.
- Kachelüberschriften wie „On“, „12“ und „- Akku“ wurden in den Varianten getestet und korrekt als Text übernommen.
- Eingebettete Vorlagen in `einrichten.html` sind identisch mit `generator/templates.json`; alle benötigten PNG-Dateien sind eingebettet.
- Der JavaScript-Generator wurde mit Node.js für mehrere Auswahlen ausgeführt.

**Kompilierung:** automatisch über `.github/workflows/firmware-build.yml` (Hauptkonfiguration + 16 Varianten).

**Nicht durchgeführt:** Hardwaretests.
