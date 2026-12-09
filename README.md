# Camper Control 3.6.11

[![Firmware-Build](https://github.com/huehnerfluesterer/camper-control/actions/workflows/firmware-build.yml/badge.svg)](https://github.com/huehnerfluesterer/camper-control/actions/workflows/firmware-build.yml)

![Camper Control – Logo mit Wohnmobil, Wasser, Batterie, Ladegerät und Bluetooth](assets/branding/camper-control-logo-2026-12-04.png)

[**Einrichtungsassistent**](https://huehnerfluesterer.github.io/camper-control/einrichten.html) · [**Interaktive Display-Demo**](https://huehnerfluesterer.github.io/camper-control/demo.html) · [**Kurzanleitung (1 Seite)**](docs/KURZANLEITUNG.pdf) · [**Installationsanleitung (PDF)**](docs/ANLEITUNG.pdf) · [**Anleitung als Markdown**](docs/ANLEITUNG.md)

> **Status:** Version **3.6.11**. Hauptkonfiguration und alle 24 Generatorvarianten (16 Gerätekombinationen, Batterie wahlweise SmartShunt oder JBD-BMS) bestehen `esphome config` (ESPHome 2026.11.2); der vollständige Build läuft ab jetzt automatisch über GitHub Actions (Abzeichen oben). **Benötigt ESPHome 2026.7.0 oder neuer.** Eine vollständige ESPHome-Kompilierung und ein systematischer Praxistest aller 16 Gerätevarianten sind noch **nicht** nachgewiesen. Die Versionsbezeichnung ist keine Zertifizierung der Hardwarekompatibilität.

## Interaktive Browser-Demo ausprobieren

![Interaktive Browser-Demo mit verstellbaren Messwerten](assets/vorschau_jpg/camper-control-3.6.2-live-demo-browser.jpg)

[**Camper Control 3.6.11 direkt im Browser testen**](https://huehnerfluesterer.github.io/camper-control/demo.html)

Die neue `demo.html` simuliert das 480 × 480-Display mit **anklickbaren Kacheln**, Hamburger-Menü, Zurück-Pfeilen und allen 16 Seiten. Rechts kannst du Wasserstand, Batterieladung, Solar-/Ladeleistung, Temperaturen, Luftfeuchtigkeit und Wasserverbrauch ändern. Die Testszenarien **Normal**, **Wasser kritisch**, **Batterie niedrig**, **Sensoren fehlen** und **Alles voll** zeigen Warnungen und Werte in Echtzeit. Auch die Bluetooth-Umgebungsliste, die Shelly-Zuordnung und Warnschwellen sind als Simulation bedienbar.

**Hinweis:** Diese Web-Demo nutzt **ausschließlich erfundene Beispielwerte** und baut keine Verbindung zum GUITION, Victron, Shelly oder SuperSense auf. Sie ist eine grafische und funktionale Nachbildung für Browser, kein ESPHome-Emulator. Die Firmwaredateien bleiben unabhängig davon unverändert.


**Aktuelles Logo (4. Dezember 2026):** Das aktuelle Signet verbindet Wohnmobil, 4-Feld-Display und Bluetooth-Symbol. Die Firmware nutzt für die schmalen Kopfzeilen einen lesbaren Schriftzug aus demselben Logo; die vollständige Bildmarke steht auf Website, im Repository und in den Anleitungen.

## Das Display

*Softwarevorschauen, aus der Firmware-Konfiguration nachgezeichnet. Messwerte und Geräteadressen sind Beispiele; auf dem Display wirken Schrift und Kanten leicht anders.*

| Aktuelle Startseite | Hauptmenü |
|:--:|:--:|
| ![Sechs Kacheln mit Beispielwerten, Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-startseite-6-kacheln.jpg) | ![Vier-Punkte-Menü, Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-hamburger-4-punkte.jpg) |

*Startseite: Stand 3.6.9, aus der Konfiguration nachgezeichnet. Hauptmenü: Softwarevorschau eines früheren Stands, Aufbau unverändert.*

Mit allen vier Geräten zeigt die Startseite **sechs Kacheln**: Wasser, Batterie, Solar, Ladegerät, Innenklima und Außentemperatur. Bei weniger Geräten erscheinen nur die eingerichteten Kacheln, größer verteilt (siehe unten). Das **Hamburger-Menü gibt es nur auf der Startseite** und enthält genau vier Punkte: Verbrauch, Meldungen, Klimasensoren und Einstellungen. Auf Unterseiten führt links oben ein Zurück-Pfeil zur übergeordneten Seite. Es gibt dort keine untere Menü- oder Klimaleiste.

## Funktionen mit aktuellen Softwarevorschauen

### 💧 Frischwasser – SuperSense SSBT

![Frischwasser – Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-frischwasser.jpg)

*Aktuelle Softwarevorschau ohne untere Menüleiste; 60 % sind Beispielwerte.*

Der SuperSense liefert Wasserstand und einen aus der eingestellten Tankgröße abgeleiteten Literwert. Die Tankfüllung wird **von unten nach oben** innerhalb der Tankkontur angezeigt. Weitere Felder: Tankgröße, errechnete Restreichweite, Wassertemperatur (`-- °C`, nicht angeschlossen) und Verbrauchsmenge. **Der SuperSense-Autostart nutzt die getestete GATT-Startsequenz `0E 01 02 03 04 05 06`.** Die Kalibrierung mit Referenzwert 2500 stammt aus einem Kanister-Test; **vor dem Einsatz am realen Wohnmobiltank prüfen und neu kalibrieren**.

Der Wasserverbrauch wird aus der Füllstandsentnahme über 15-Minuten-Zeitfenster geschätzt. Erst nach ausreichender Historie ist eine 24-Stunden-Aussage sinnvoll. Nach Neustarts oder längeren Messausfällen beginnt die Historie neu.

### 🔋 Batterie – Victron SmartShunt oder JBD-BMS

![Batterie – Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-batterie.jpg)

*Aktuelle Softwarevorschau.*

Anzeige von Ladezustand (%) mit Füllstandsgrafik im Batteriesymbol sowie Spannung (V), Strom (A) und verbrauchter Kapazität (Ah). Grafik und Prozentwert färben sich gelb bzw. rot, sobald die Warnschwellen erreicht sind. Die Ah-Angabe stammt vom **SmartShunt-Zähler seit dessen Synchronisation/Vollladung**, nicht automatisch aus den letzten 24 Stunden.

**Alternativ JBD-BMS (Xiaoxiang):** Batterien mit eingebautem JBD-BMS, z. B. Basen Green oder Redodo, können statt eines SmartShunts die Batteriekachel speisen. Im Einrichtungsassistenten bei *Batterie* „JBD-BMS (Xiaoxiang)“ wählen und nur die Bluetooth-MAC des BMS eintragen. Das Display verbindet sich aktiv mit dem BMS (Komponente [`syssi/esphome-jbd-bms`](https://github.com/syssi/esphome-jbd-bms), fest Version 2.6.0) und fragt es alle 5 Sekunden ab. „Verbraucht“ wird aus Rest- minus Nennkapazität berechnet. Solange das Display verbunden ist, kann die Xiaoxiang-App meist nicht gleichzeitig verbinden. Der Batteriefluss in der Verbrauchsübersicht wird aus Batteriespannung × Strom berechnet und zeigt die **Nettoleistung an der Batterie**, nicht den gesamten Verbrauch aller 12-V-Geräte.

### ☀️ Solar – Victron SmartSolar MPPT

![Solar – Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-solar.jpg)

*Aktuelle Softwarevorschau.*

Anzeige von PV-Leistung (W), Ladestrom (A), Batteriespannung (V), Tagesertrag (kWh) und Ladestatus. Der Tagesertrag wird direkt aus dem vom MPPT bereitgestellten `YIELD_TODAY`-Wert gelesen.

### 🔌 Ladegerät – Victron Blue Smart

![Ladegerät – Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-ladegeraet.jpg)

*Aktuelle Softwarevorschau.*

Anzeige von DC-Ladeleistung (W), Batteriespannung (V), Ladestrom (A) und Ladestatus. Entwickelt für den Blue Smart IP22. Andere Victron-Blue-Smart-Ladegeräte mit Bluetooth (z. B. IP65, IP67) senden voraussichtlich denselben Datentyp, sind aber nicht getestet. Ladebooster (Orion Smart, Orion XS) nutzen einen anderen Datentyp und werden derzeit nicht unterstützt.

### 🌡️ Klima – Shelly BLU H&T

**Innen:** Temperatur (°C) und Luftfeuchtigkeit (%). **Außen:** Temperatur (°C). Die Startkacheln stehen immer auf der Startseite. Ein noch nicht zugeordneter Sensor zeigt `--`; es werden keine Beispielwerte im laufenden Display vorgetäuscht.

Über **Hamburger → Klimasensoren → Bluetooth-Gerät auswählen** lassen sich ein Shelly für innen und ein weiterer für außen zuordnen. Das System verarbeitet derzeit **unverschlüsselte BTHome-v2-BLE-Werbesignale**. Bei aktivierter Verschlüsselung ist diese direkte Auswertung noch nicht implementiert. Die Zuordnung wird auf dem Gerät gespeichert.

### 📊 Verbrauch

![Softwarevorschau der Verbrauchsseite](assets/vorschau_jpg/camper-control-3.6.2-verbrauch.jpg)

*Softwarevorschau mit Beispielzahlen; nicht die echten Messwerte deines Displays.*

Fünf Felder: Batteriefluss (W), Wasserverbrauch (L), Solar-Tagesertrag (kWh), entnommene Ah und geschätzte Wasserreichweite (Tage). Die Wasserverbrauchshistorie wird derzeit nur im RAM gespeichert. Reichweitenwerte sind Schätzungen.

### 🔔 Meldungen

![Softwarevorschau der Meldungsseite](assets/vorschau_jpg/camper-control-3.6.2-meldungen.jpg)

*Softwarevorschau mit fiktiven Warnungen; die reale Anzeige entsteht aus den Sensorwerten.*

Aktive Wasser- und Batteriewarnungen verwenden die unter **Einstellungen → Warnschwellen** gesetzten Grenzwerte. Hinzu kommen nach vorherigem Empfang erkannte Datenstörungen von SuperSense und SmartShunt sowie Ladegerät-Ereignisse. Ein Verlauf bewahrt maximal 20 Ereignisse im RAM; nach Neustart wird er geleert. Bei Entwarnung wird die aktive Meldung ausgeblendet und die Zustandsänderung protokolliert. Es wird **kein roter Punkt mehr am Hamburger-Menü** angezeigt.

### 📶 Bluetooth-Umgebung und Diagnosen

Tippen auf das Bluetooth-Symbol der Startseite öffnet eine BLE-Umgebungsliste. Sie zeigt Gerätenamen (sofern ausgesendet), MAC-Adresse und RSSI-Empfangsstärke. Es können bis zu 30 erkannte BLE-Geräte verwaltet werden; die Liste zeigt sechs Einträge pro Seite. **Klassische Bluetooth-Geräte ohne BLE-Werbesignale erscheinen nicht.**

Die Einstellungen führen zu Tankgröße, SuperSense-Diagnose, Victron-Geräten und Warnschwellen. Die Day/Night-Tasten ändern die Displayhelligkeit.

| Einstellungen | Bluetooth-Umgebung |
|:--:|:--:|
| ![Einstellungen – Softwarevorschau](assets/vorschau_jpg/camper-control-3.6.2-einstellungen.jpg) | ![Bluetooth-Liste mit Shelly-Sensoren oben](assets/vorschau_jpg/ble_scan.jpg) |

| Warnschwellen | Tank kalibrieren | System |
|:--:|:--:|:--:|
| ![Warnschwellen mit runden Tasten](assets/vorschau_jpg/settings_warn.jpg) | ![Tank kalibrieren](assets/vorschau_jpg/tank_kalibrieren.jpg) | ![Systemdiagnose](assets/vorschau_jpg/system.jpg) |

*Stand 3.6.9, aus der Firmware-Konfiguration nachgezeichnet. Messwerte und MAC-Adressen sind erfunden. Die Versionszeile in den Einstellungen öffnet die Systemdiagnose.*


## Installation: in drei Schritten

1. [**Einrichtungsassistent auf GitHub Pages öffnen**](https://huehnerfluesterer.github.io/camper-control/einrichten.html). Vorhandene Geräte auswählen, **Bluetooth-MAC** und bei Victron die **32-stelligen BLE-Schlüssel** eingeben; optional Startkachel-Namen ändern und ein **eigenes Logo** hochladen (wird nur im Browser umgerechnet). Der Generator unterstützt 16 Kombinationen aus SuperSense, Batterie (SmartShunt oder JBD-BMS), SmartSolar und Blue-Smart-Ladegerät, einschließlich der Shelly-/BLE-Basis ohne diese vier Geräte.
2. ZIP lokal herunterladen, **entpacken** und `camper-control.yaml`, `secrets.yaml` sowie alle PNG-Dateien zusammen in den ESPHome-Konfigurationsordner kopieren. Für die manuelle Einrichtung unter [`firmware/`](firmware/) liegt die unveränderte Vollkonfiguration, und [`secrets.example.yaml`](firmware/secrets.example.yaml) ist **nur ein Beispiel**.
3. ESPHome-Konfiguration prüfen und die Firmware per **USB** auf das GUITION-4848S040 installieren. Nach dem Start die Bluetooth-Werte, Tankgröße, Kalibrierung und gegebenenfalls Shelly-Zuordnung kontrollieren.

Details mit Fehlersuche: [**Installationsanleitung**](docs/ANLEITUNG.md) oder [**PDF**](docs/ANLEITUNG.pdf).

**Sicherheits- und Datenschutz-Hinweis:** `secrets.yaml` enthält persönliche Geräteadressen und Victron-Schlüssel. **Niemals nach GitHub hochladen**, auch nicht in Screenshots oder Logdateien. In `.gitignore` ist die Datei ausgeschlossen. Im Browser werden die eingegebenen Geheimnisse nur lokal zur Download-Datei verarbeitet. Die ESPHome-Installation per USB ist in dieser Konfiguration vorgesehen (kein konfiguriertes WLAN/API/OTA).

## Repository-Aufbau

```text
.
├── README.md
├── einrichten.html           # Offlinefähiger Generator, 16 Kombinationen
├── index.html               # GitHub-Pages-Startseite
├── demo.html                # Bebilderte Funktionsübersicht
├── firmware/
│   ├── camper-control.yaml  # Vollausstattung, aktuelle Version 3.6.11
│   ├── secrets.example.yaml # Platzhalter, niemals echte Schlüssel hochladen
│   └── *.png                # PNGs, direkt neben der YAML erforderlich
├── assets/
│   ├── vorschau/            # Aktuelle Softwarevorschauen als PNG
│   └── vorschau_jpg/        # Aktuelle Softwarevorschauen als JPG
├── docs/
│   ├── ANLEITUNG.md
│   └── ANLEITUNG.pdf
├── CHANGELOG.md
└── .gitignore
```

## Technischer Status und Grenzen

- ESPHome-Basis: ESP32-S3 (ESP-IDF), LVGL, BLE-Tracker und SuperSense-BLE-Client.
- Victron über die ESPHome-Komponente [`Fabian-Schmidt/esphome-victron_ble`](https://github.com/Fabian-Schmidt/esphome-victron_ble), als korrigierte Kopie im Ordner [`components/victron_ble`](components/victron_ble/HERKUNFT.md), weil das Original mit aktuellen ESPHome-Versionen nicht mehr kompiliert. Der erste Build benötigt dafür und für Schriftarten eine Internetverbindung auf dem Build-Rechner.
- Die **aktuelle Versionsbezeichnung** enthält kein „BETA“. Trotzdem ist der vollständige Firmware-Build noch nicht unabhängig verifiziert; die Sensor-Kalibrierung und BTHome-Auswertung müssen mit echter Hardware geprüft werden.
- Nicht ausgewählte Messgeräte erscheinen nicht auf der Startseite; die übrigen Kacheln werden größer verteilt. Intern bleiben alle Anzeige-IDs erhalten, nur die Sichtbarkeit und Position ändern sich.
- **Keine Cloud** für die Anzeigen vorgesehen, kein vorkonfiguriertes WLAN.

## Version

**Camper Control 3.6.11** · 9. Dezember 2026 · [Änderungsübersicht](CHANGELOG.md)



## Neu in Version 3.6.11

- **Batterie wahlweise über JBD-BMS (Xiaoxiang):** Im Einrichtungsassistenten lässt sich die Batteriequelle wählen. Mit JBD-BMS (z. B. Basen Green) genügt die Bluetooth-MAC; Kachel, Batterieseite, Warnungen und Verbrauch funktionieren wie mit dem SmartShunt.
- **Eigenes Logo** im Einrichtungsassistenten (seit 9. Dezember).

## Neu in Version 3.6.10

- **Warnfarben auf den Unterseiten:** Auf der Batterieseite füllt sich das Batteriesymbol jetzt wie der Wassertank, grün, gelb oder rot nach deinen Warnschwellen. Der Prozentwert hat dieselbe Farbe, darunter erscheint bei Bedarf „! BATTERIE NIEDRIG“ bzw. „!! BATTERIE KRITISCH“. Auf der Wasserseite färben sich Tankfüllung und Prozentwert ebenfalls gelb bzw. rot, die Warnbox hat jetzt denselben Stil wie bei der Batterie.

## Neu in Version 3.6.9

- **Startseite passt sich der Geräteauswahl an:** Nur eingerichtete Geräte bekommen eine Kachel, dazu immer Innen und Außen. Bei 4 Kacheln entstehen 2 × 2 große Kacheln, bei ungerader Anzahl wird die letzte Kachel breit. Mit allen vier Geräten bleibt alles wie bisher.

![Startseite für alle 16 Gerätekombinationen, aus der Konfiguration nachgezeichnet](assets/vorschau/startseite-alle-16-varianten.png)

*Startseite für alle 16 Kombinationen, aus der jeweiligen Konfiguration nachgezeichnet (Beispielwerte). Auf dem Display sehen Schrift und Kanten leicht anders aus.*

## Neu in Version 3.6.8

- **Weniger Stromverbrauch:** Das Display dimmt nach **15 s** ohne Berührung (vorher 30 s) und schaltet die Beleuchtung nach **45 s** aus (vorher 90 s). Ein Tippen weckt es wie gewohnt. WLAN ist in dieser Konfiguration grundsätzlich nicht aktiv.

## Neu in Version 3.6.7

- **Warnschwellen neu gestaltet:** runde „–“/„+“-Tasten mit dem Wert in der Mitte, farbige Markierung für Gelb und Rot, sofortige Anzeige beim Tippen und schnelles Weiterzählen beim Gedrückthalten.

## Neu in Version 3.6.6

- **Tank kalibrieren am Display:** *Einstellungen → SuperSense Diagnose → Tank kalibrieren.* Bei leerem Tank „LEER übernehmen“, bei vollem Tank „VOLL übernehmen“ jeweils **2 Sekunden halten**. Die Werte bleiben nach Neustarts erhalten; „Werkswerte“ stellt 0 / 2500 wieder her.
- **Systemdiagnose:** *Einstellungen → System · Version.* Laufzeit, letzter Neustartgrund, freier Speicher (aktuell/minimal), größter Speicherblock, PSRAM, Loop-Zeit, empfangene BLE-Pakete pro Minute und SuperSense-Verbindungen.
- **Frostwarnung** aus dem Außensensor: gelb ab 3 °C, rot ab 0 °C (Entwarnung erst 1 K darüber).
- **Batteriewarnung** für die Shelly-Klimasensoren: gelb ab 15 %, rot ab 5 % (Entwarnung ab 25 %).
- **Automatischer Build:** GitHub Actions prüft bei jeder Änderung die Konsistenz von Firmware, Generator und Assistent und kompiliert alle 17 Konfigurationen.

## Bluetooth in Version 3.6.5

Der BLE-Tracker scannt weiterhin **ausschliesslich passiv** und wird zur Laufzeit nie gestoppt oder umgeschaltet (Stabilitaetsmodus aus 3.6.4). Neu in 3.6.5:

- **Shelly BLU H&T / BTHome-Sensoren** werden an ihren BTHome-Daten erkannt, als „BTHome-Sensor“ beschriftet (falls kein Name gesendet wird) und **oben in der Liste** angezeigt.
- Das Tippen auf eine Zeile waehlt **immer das angezeigte Geraet** (vorher konnte bei voller Liste ein anderes Geraet zugeordnet werden).
- Blaettern und Oeffnen der Liste werden **sofort** angezeigt; die Liste wird zusaetzlich alle 6 Sekunden aktualisiert.
- Groesseres Scanfenster (150 ms von 320 ms) fuer zuverlaessigeren Empfang der seltenen Shelly-Pakete.
- Robusterer BTHome-Parser (Tastendruck- und Geraete-ID-Pakete brechen die Auswertung nicht mehr ab).

Details und Testanleitung: [BLUETOOTH_3_6_5.md](BLUETOOTH_3_6_5.md).
