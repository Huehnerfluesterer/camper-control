# Camper Control – Änderungen

## 3.6.11 – Batterie wahlweise über JBD-BMS (2026-12-09)

- Einrichtungsassistent: Bei „Batterie“ ist die Quelle wählbar, **Victron SmartShunt** oder **JBD-BMS (Xiaoxiang)**, z. B. Basen Green oder Redodo. Beim BMS genügt die Bluetooth-MAC (`bms_mac` in `secrets.yaml`), das Schlüsselfeld entfällt.
- Acht neue Generatorvorlagen (`1b` … `15b`) für alle Kombinationen mit Batterie: SmartShunt-Eintrag entfernt, stattdessen `ble_client` + `jbd_bms_ble` (externe Komponente `syssi/esphome-jbd-bms`, fest auf 2.6.0). Dieselben Sensor-IDs (`battery_soc`, `battery_voltage`, `battery_current`, `battery_consumed`), daher funktionieren Kachel, Batterieseite, Warnfarben, Warnungen und Verbrauch unverändert. „Verbraucht“ = Restkapazität − Nennkapazität (negativ wie beim SmartShunt). Abfrage alle 5 s, Timeout 40 s.
- Ohne weitere Victron-Geräte wird die Victron-Komponente in BMS-Varianten nicht mehr eingebunden.
- Meldung „Batterie-BMS ohne Daten“ statt „SmartShunt ohne Daten“ in BMS-Varianten.
- Werkzeuge: `tools/make_bms_variants.py` erzeugt die BMS-Vorlagen aus den SmartShunt-Vorlagen; `build_variants.py` und der Firmware-Build kennen die neuen Varianten (25 Build-Jobs); `bms_mac` in `secrets.example.yaml`.
- Firmware-Version 3.6.11 in allen Varianten; SmartShunt-Varianten sonst unverändert.
- Ohne Hardwaretest mit einem echten JBD-BMS; geprüft mit `esphome config`, Code-Erzeugung und Browser-Test des Assistenten.

## Einrichtungsassistent: eigenes Logo (2026-12-09, Firmware unverändert 3.6.10)

- Neuer Abschnitt „Eigenes Logo“: Bilddatei (PNG, JPG, SVG, WebP, max. 10 MB) wählen; der Browser passt sie ohne Verzerrung auf 220 × 52 und 166 × 40 Pixel an und ersetzt damit `camper_logo_home.png` und `camper_logo_small.png` im ZIP. Die YAML bleibt unverändert.
- Vorschau beider Größen auf Display-Hintergrund; Option „Weißen Hintergrund entfernen“ (Farbe-zu-Transparenz, ohne hellen Saum an Kanten); „Standardlogo verwenden“ setzt zurück.
- „Nur YAML für Update“ liefert mit eigenem Logo ein kleines ZIP aus YAML und den beiden Logo-Dateien, sonst wie bisher nur die YAML.
- Das Bild wird ausschließlich lokal im Browser verarbeitet.
- Versionsangaben im Assistenten vereinheitlicht (überall 3.6.10).

## 3.6.10 – Warnfarben auf den Unterseiten (2026-12-07)

- Batterieseite: Füllstandsbalken im Batteriesymbol (wie beim Wassertank), grün/gelb/rot nach den Warnschwellen. Dunkle Töne, damit der Blitz lesbar bleibt.
- Batterieseite: Prozentwert in Warnfarbe und Warnbox „! BATTERIE NIEDRIG“ / „!! BATTERIE KRITISCH“ unter den Messwerten.
- Wasserseite: Tankfüllung und Prozentwert färben sich gelb bzw. rot. Die Warnbox sitzt jetzt wie auf der Batterieseite in voller Breite unter der Karte.
- Gleiche Logik in allen 16 Generatorvarianten und in der Browser-Demo.
- Hinweis: Nach dem Update das Display einmal per USB neu installieren.

## 3.6.9 – Startseite passt sich der Geräteauswahl an (2026-12-07)

- Nur ausgewählte Geräte erhalten eine Startkachel, dazu immer Innen und Außen.
- Layout je Kachelanzahl: 6 → 3 × 2 (unverändert), 5 → 2 × 2 + eine breite, 4 → 2 × 2 groß, 3 → 2 + eine breite, 2 (nur Klima) → zwei breite.
- Inhalt größerer Kacheln senkrecht zentriert; Pfeil und Fortschrittsbalken passen sich der Breite an.
- Technisch: alle sechs Kachel-Widgets bleiben in jeder Variante (gleiche IDs für die Anzeige-Updates); nicht ausgewählte sind ausgeblendet. Variante mit allen vier Geräten ist unverändert.
- Neue Übersicht `assets/vorschau/startseite-alle-16-varianten.png` (aus der Konfiguration nachgezeichnet).
- Vorschaubilder aktualisiert bzw. neu: Startseite (mit Beispielwerten), Einstellungen, Warnschwellen, SuperSense-Diagnose, Bluetooth-Liste, Tank kalibrieren, System; alle aus der Firmware-Konfiguration nachgezeichnet. README und Anleitung zeigen die neuen Seiten.
- Texte in Assistent, README und Anleitung angepasst; PDFs neu erzeugt.
- Ladegerät allgemein als „Victron Blue Smart Ladegerät“ bezeichnet statt nur „IP22“ (Assistent, README, Anleitung, Demo). Interne IDs und `secrets.yaml`-Schlüssel (`ip22_mac`, `ip22_key`) bleiben unverändert, damit bestehende Konfigurationen weiter funktionieren.
- Demo: Batteriekachel färbt sich jetzt wie am Display gelb/rot, sobald der Ladezustand die Warnschwellen erreicht. Warnfarben der Kacheln an die Firmware angeglichen (Gelb war vorher rot).

## 3.6.8 – Weniger Stromverbrauch (2026-12-07)

- Display dimmt nach 15 s ohne Berührung (vorher 30 s), Beleuchtung aus nach 45 s (vorher 90 s).
- Dimmstufen unverändert: Wegen der Gammakorrektur (2,8) entsprechen 15 % / 12 % nur ca. 0,5 % / 0,3 % LED-Leistung; tiefer dimmen spart praktisch nichts.
- Dokumentation: Helligkeit, Stromsparen und „kein WLAN“ in der Anleitung beschrieben; PDFs neu erzeugt.

## 3.6.7 – Warnschwellen-Seite neu gestaltet (2026-12-07)

- Stepper je Schwelle: runde Tasten „–“ und „+“ (58 × 58 px) mit dem Wert groß in der Mitte; vorher standen vier kleine Tasten direkt aneinander.
- Farbiger Punkt vor „Gelb“ und „Rot“, Trennlinie zwischen den Zeilen, Karten nutzen die volle Bildschirmhöhe.
- Tasten leuchten beim Drücken auf; Gedrückthalten zählt fortlaufend weiter.
- Werte werden sofort nach dem Tippen angezeigt (vorher bis zu 2 s Verzögerung).
- Logik und gespeicherte Werte unverändert.
- Dokumentation auf 3.6.7 gebracht: Anleitung (Markdown und PDF) neu gegliedert, Kurzanleitung neu, Versionsangaben auf Projektseite, Assistent und Demo aktualisiert.

## 3.6.6 – Kalibrierung, Diagnose, Warnungen, automatischer Build (2026-12-07)

- **Tankkalibrierung am Display** (neue Seite über *SuperSense Diagnose*): Leer- und Vollwert per 2-Sekunden-Druck übernehmen, dauerhaft gespeichert, mit Plausibilitätsprüfung (aktueller Messwert, mindestens 100 Rohwert-Einheiten Abstand). Wasserstand und Verbrauch rechnen jetzt mit Zwei-Punkt-Kalibrierung. Der Vollwert war vorher fest 2500 und ging nicht in den Flash.
- **Systemdiagnose-Seite** (über die Versionszeile in den Einstellungen): Laufzeit, Reset-Grund, Heap aktuell/minimal, größter Block, PSRAM, Loop-Zeit, BLE-Pakete pro Minute, SuperSense-Verbindungen; Aktualisierung alle 10 s, kritische Werte farbig.
- **Frostwarnung** (Außensensor): gelb ≤ 3 °C, rot ≤ 0 °C, 1 K Hysterese.
- **Batteriewarnung** Shelly innen/außen (BTHome 0x01): gelb ≤ 15 %, rot ≤ 5 %, Entwarnung ab 25 %. Beim Lösen eines Sensors verschwindet die Warnung.
- Meldungszentrale von 4 auf 7 Warnplätze erweitert (Blättern wie bisher, 3 pro Seite).
- **Build-Korrektur Victron:** Die externe Komponente `Fabian-Schmidt/esphome-victron_ble` (Stand Juni 2025) kompiliert ab ESPHome 2026.5 nicht mehr (`str_snprintf` nicht deklariert). Eine korrigierte Kopie liegt jetzt in `components/victron_ble/` (Korrektur aus Upstream-PR #148, Herkunft und Lizenz in `HERKUNFT.md` und `LICENSE`) und wird über `github://Huehnerfluesterer/camper-control@main` eingebunden. Betrifft 14 der 16 Varianten (alle mit SmartShunt, Solar oder Ladegerät).
- GitHub-Workflow: `cache: pip` entfernt (brach ohne `requirements.txt` ab); Build startet auch bei Änderungen in `components/`.
- **GitHub Actions:** Workflow `firmware-build.yml` mit Konsistenzprüfung (`tools/check_consistency.py`) und Kompilierung von Hauptkonfiguration + 16 Varianten (`tools/build_variants.py`). README mit Build-Abzeichen.

**Prüfstatus:** `esphome config` für Hauptkonfiguration und alle 16 Varianten erfolgreich (ESPHome 2026.11.2); neue Meldungslogik separat mit g++ getestet. Erster vollständiger Compile erfolgt im GitHub-Workflow; Hardwaretest steht aus. Web-Demo, PDF-Anleitungen und Vorschaubilder zeigen die neuen Seiten noch nicht.

## 3.6.5 – Bluetooth- und Wartungskorrekturen (2026-12-07)

**Bluetooth**
- Behoben: Beim Tippen auf einen Listeneintrag konnte bei voller Liste (30 Geräte) ein anderes Gerät als das angezeigte als Klimasensor zugeordnet werden. Jede Zeile merkt sich jetzt ihre MAC-Adresse.
- Behoben: Der BTHome-Parser verwarf ganze Pakete, sobald ein Tastendruck (0x3A), „Batterie schwach“ (0x15), Licht (0x1E) oder Geräte-/Firmware-ID (0xF0–0xF2) enthalten war. Diese Felder werden jetzt übersprungen.
- Behoben: Gerätenamen werden UTF-8-sicher gekürzt und von Steuerzeichen befreit.
- Neu: BTHome-Sensoren werden im passiven Scan an der Service-UUID 0xFCD2 erkannt, als „BTHome-Sensor“ beschriftet und oben einsortiert.
- Neu: Liste wird beim Öffnen und Blättern sofort aktualisiert (zusätzlich alle 6 s); nach „Zurück“ aus der Zuordnung bleibt sie gefüllt.
- Geändert: Scanfenster 150 ms von 320 ms (vorher ESPHome-Standard 30 ms). Bei SuperSense-Verbindungsproblemen testweise wieder entfernen.
- Geändert: Der Namens-Cache im Flash speichert nur noch BTHome- und zugeordnete Sensoren.
- Unverändert: ausschließlich passiver Scan, keine Laufzeit-Umschaltung des Trackers.

**System**
- Logger auf `UART0` statt `USB_SERIAL_JTAG`. GPIO19/20 sind auf dem 4848S040 Touch- bzw. Displayleitungen; Logs kommen jetzt über die USB-C-Buchse.
- Neu: Diagnose im Log (Tag `diag`): freier Heap, größter Block, PSRAM jede Minute, Reset-Grund nach dem Start.
- Wasserverbrauch: Eine Datenlücke von über 15 min löscht nicht mehr die 24-h-Historie.
- `image:` auf das neue Plattform-Format umgestellt (altes Format entfällt mit ESPHome 2027.1.0). **Benötigt ESPHome ≥ 2026.7.0.**
- Generator: Kachelüberschriften werden in Anführungszeichen eingesetzt (Namen wie „On“, „12“ oder „- Tank“ brechen die YAML nicht mehr).

**Prüfstatus:** Hauptkonfiguration und alle 16 Varianten bestehen `esphome config` mit ESPHome 2026.11.2. Vollständige Kompilierung und Hardwaretest stehen aus. Die PDF-Anleitungen und Vorschaubilder zeigen noch Stand 3.6.4.

## 3.6.4 – Bluetooth-Stabilitaetsmodus (2026-12-07)

- **Absturzverdacht:** 3.6.3 stoppte und startete den ESP32-BLE-Tracker beim Oeffnen und Verlassen der Bluetooth-Geräteliste.
- **Sicherheitsfix:** aktiven Scan und dessen Laufzeit-Umschaltung vorlaeufig ausgeschaltet. Normalbetrieb, Liste und Shelly-Zuordnung verwenden durchgaengig den passiven Scan.
- **LVGL-Entlastung:** die BLE-Liste wird alle **6 Sekunden** statt alle 2 Sekunden neu gezeichnet.
- Namen aus BLE-Werbesignalen und bereits gespeicherte Namen bleiben verfuegbar. Namen aus Scan-Responses, die einen aktiven Scan erfordern, koennen fehlen.
- SuperSense-GATT-Startsequenz, Victron-Empfang, Shelly-Messwerte und die 16 Generatorvarianten bleiben im Code vorhanden.
- Das ist eine **vorsichtige Stabilitaetsfassung**, keine nachgewiesene Hardware-Reparatur. USB-Logs bei einem weiteren Hänger benoetigt.

## 3.6.3 – BLE-Namenssuche (2026-12-05, in 3.6.4 wieder deaktiviert)

- Aktive BLE-Suche nur beim Öffnen der Bluetooth-Liste beziehungsweise Shelly-Zuordnung (maximal 30 Sekunden).
- Nach Schließen der Liste und nach Zeitablauf automatischer Wechsel zurück zum passiven Scan.
- Zuletzt empfangene BLE-Namen MAC-gebunden über Neustarts speichern (begrenzter Flash-Cache).
- SuperSense-GATT-Startsequenz und passive Victron-/Shelly-Datenverarbeitung unverändert.
- Hardwaretest des dynamischen Moduswechsels steht aus.

## Branding-Aktualisierung – 4. Dezember 2026

- Aktuelles Camper-Control-Logo des Projektinhabers mit Bluetooth-Symbol eingebunden.
- Neue Logo-Grafiken für Display, Online-Demo, Generator, Website, README und PDF-Dokumentation.
- Keine Änderung am Bluetooth-Protokoll oder an den Sensorberechnungen.

## 3.6.2 – 2026-12-03 (aktuelle Veröffentlichung)

- Versionsbezeichnung ohne „BETA“; Einstellungsanzeige auf **Version 3.6.2** angepasst.
- Sechs gleich große Startkacheln: Wasser, Batterie, Solar, Ladegerät, Innen, Außen.
- Hamburger-Menü ausschließlich auf der Startseite: Verbrauch, Meldungen, Klimasensoren, Einstellungen.
- Unterseiten nur mit Zurück-Pfeil; untere Klimaleiste und roter Menüpunkt entfallen.
- SuperSense, Victron-Daten, Bluetooth-Scanner, Wasserverbrauch, Reichweite und Meldungslogik aus vorherigen Entwicklungsständen übernommen.
- Neu: GitHub-Pages-Einrichtungsassistent für 16 Kombinationen, bebilderte README, HTML-Galerie und Installationsanleitung.

**Prüfstatus:** Struktur-/Gerätevarianten-Prüfung abgeschlossen; vollständige ESPHome-Kompilierung und umfassende Hardwaretests stehen noch aus. Keine Aussage über zertifizierte Stabilität.

### Web-Demo (zur Firmware-Version 3.6.2)

- Interaktive `demo.html` mit simulierten Messwerten, Szenarien und Navigation über alle 16 Seiten.
- Startseite und README verlinken die Demo. Kein Eingriff in ESPHome-Firmware oder Konfiguration.
