# Prüfumfang

Die 16 im Einrichtungsassistenten eingebetteten YAML-Varianten wurden auf YAML-Syntax, globale Typangaben, doppelte IDs, referenzierte Variablen, Menüziele und benötigte PNG-Dateien geprüft.

Der JavaScript-Generator wurde unabhängig von einem Browser mit Node.js ausgeführt. ZIP-Dateien für die Auswahlen 0, 1, 7, 8 und 15 wurden erfolgreich erstellt und mit Python `zipfile` auf Lesbarkeit und CRC kontrolliert.

**Nicht durchgeführt:** vollständiger ESPHome-Build für alle Varianten; Flashen der aktuellen Version 3.6.2 und Hardwaretests aller Victron-/SuperSense-/Shelly-Kombinationen.
