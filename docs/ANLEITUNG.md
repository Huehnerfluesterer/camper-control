# Camper Control 3.6.6 – Installations- und Bedienungsanleitung

**Geltungsbereich:** GUITION-4848S040, ESP32-S3, 480 × 480 Pixel. Veröffentlichungsstand: 7. Dezember 2026. Aktuelle Versionsbezeichnung ohne BETA. Der vollständige ESPHome-Firmware-Build und die Funktion aller Gerätevarianten sind noch nicht abschließend verifiziert.

![Camper Control – aktuelles Logo](../assets/branding/camper-control-logo-pdf.jpg){ width=94% }

**Aktuelles Logo:** Wohnmobil mit Vierfeldanzeige und Bluetooth-Symbol, Stand 4. Dezember 2026. Auf dem 480×480-Display kommt eine kompakte Schriftzug-Variante zum Einsatz.

## 1. Was wird benötigt?

- GUITION-4848S040 mit ESP32-S3, USB-Datenkabel und ein Computer mit ESPHome.
- Für Wasser: SuperSense SSBT (Bluetooth-MAC-Adresse).
- Für Batterie: Victron SmartShunt (Bluetooth-MAC und 32-stelliger BLE-Schlüssel).
- Für Solar: Victron SmartSolar MPPT (Bluetooth-MAC und 32-stelliger BLE-Schlüssel).
- Für Ladegerät: Victron Blue Smart IP22 (Bluetooth-MAC und 32-stelliger BLE-Schlüssel, sofern kompatibel).
- Optional: ein oder zwei Shelly BLU H&T für Innen- und Außentemperatur und Innenluftfeuchtigkeit; unverschlüsselte BTHome-v2-Werbesignale sind erforderlich.
- Internetzugang auf dem Build-Computer beim ersten Kompilieren (externer Victron-Komponent und Fonts).

## Hinweise zu Version 3.6.6

- **Tank kalibrieren:** *Einstellungen → SuperSense Diagnose → Tank kalibrieren.* Tank vollständig leeren, etwa 1 Minute warten, bis der angezeigte Wert stabil ist, dann „LEER übernehmen“ 2 Sekunden halten. Danach Tank ganz füllen, wieder 1 Minute warten, „VOLL übernehmen“ 2 Sekunden halten. Ohne aktuellen Messwert oder bei zu kleinem Abstand zwischen Leer und Voll wird nichts gespeichert. Nach einer Kalibrierung beginnt die Verbrauchsbilanz neu.
- **Systemdiagnose:** *Einstellungen → System · Version.* Rote Werte bei „Heap frei“ (unter 20 kB) oder „Loop-Zeit“ (über 500 ms) sowie 0 BLE-Pakete/min deuten auf ein Problem hin. Bei einem Hänger nach dem Neustart diese Seite fotografieren.
- **Frost- und Batteriewarnungen** erscheinen in der Meldungszentrale, sobald ein Außen- bzw. Klimasensor zugeordnet ist.

## Hinweise zu Version 3.6.5

- **ESPHome 2026.7.0 oder neuer** ist erforderlich (neues Format der Bilddateien).
- Die Bluetooth-Geraeteliste scannt ausschliesslich **passiv**. Shelly BLU H&T erscheinen als „BTHome-Sensor“ ganz oben in der Liste, auch wenn sie keinen Namen senden.
- **Logs:** Das ESPHome-Protokoll kommt jetzt ueber die normale USB-C-Buchse (UART0). Einmal pro Minute erscheinen Zeilen mit dem Tag `diag` (freier Speicher), nach jedem Start der letzte Reset-Grund. Diese Zeilen bei einem Haenger bitte mitschicken.
- Die Warnung von ESPHome zu GPIO19/GPIO20 und USB-Serial-JTAG ist bei diesem Board erwartbar und kann ignoriert werden.

## 2. Die aktuelle Oberfläche

### Startseite

![Startseite Camper Control 3.6.4](../assets/vorschau_jpg/startseite-6-kacheln.jpg){ width=70% }

Die Startseite zeigt die sechs Kacheln **Wasser**, **Batterie**, **Solar**, **Ladegerät**, **Innen** und **Außen**. Durch Antippen öffnet sich die jeweilige Detailseite beziehungsweise die Klimasensor-Einrichtung. Nicht konfigurierte oder nicht erreichbare Sensoren erscheinen als `--`.

Oben links befindet sich **nur auf der Startseite** das Hamburger-Menü. Es enthält **Verbrauch**, **Meldungen**, **Klimasensoren** und **Einstellungen**. Das Bluetooth-Symbol oben rechts öffnet die BLE-Geräteliste. Auf den Unterseiten führt der Zurück-Pfeil zur übergeordneten Ansicht. Es gibt auf Unterseiten **keine Klimaleiste** und keinen Warnpunkt am Hamburger.

### Frischwasser

![Frischwasser Camper Control 3.6.4](../assets/vorschau_jpg/frischwasser.jpg){ width=62% }

Die Frischwasserseite zeigt den Füllstand in **Prozent** und **Liter**. Die Tankfüllung wird **von unten nach oben** innerhalb der Tankkontur dargestellt. Zusätzlich werden Tankgröße, Restreichweite, Wassertemperatur und Verbrauch bisher angezeigt.

### Batterie

![Batterie Camper Control 3.6.4](../assets/vorschau_jpg/batterie.jpg){ width=62% }

Die Batterieseite zeigt Ladezustand (%), Spannung (V), Strom (A) und verbrauchte Kapazität (Ah). Die Ah-Angabe stammt vom SmartShunt-Zähler und ist **kein** automatischer 24-h-Verbrauch.

### Solar

![Solar Camper Control 3.6.4](../assets/vorschau_jpg/solar.jpg){ width=62% }

Die Solarseite zeigt PV-Leistung (W), Ladestrom (A), Batteriespannung (V), Tagesertrag (kWh) und Ladestatus. Der Tagesertrag wird direkt aus dem SmartSolar-MPPT übernommen.

### Ladegerät

![Ladegerät Camper Control 3.6.4](../assets/vorschau_jpg/ladegeraet.jpg){ width=62% }

Die Ladegeräteseite zeigt DC-Ladeleistung (W), Ladespannung (V), Ladestrom (A) und Ladestatus.

### Einstellungen

![Einstellungen Camper Control 3.6.4](../assets/vorschau_jpg/einstellungen.jpg){ width=62% }

Die Einstellungsseite enthält Version, Tankgröße, SuperSense-Diagnose, Victron-Geräte und Warnschwellen sowie die Tasten **Tag** und **Nacht**.

## Browser-Demo ohne Hardware ausprobieren

Öffne im Browser [`demo.html`](../demo.html) oder über GitHub Pages die **interaktive Display-Demo**. Du kannst die sechs Startkacheln, die vier Hamburger-Einträge und die Unterseiten ausprobieren. Rechts befinden sich Schieberegler für simulierte Wasser-, Strom-, Solar- und Klimawerte sowie verschiedene Warnszenarien. Es werden **keine echten Bluetooth-Geräte** verwendet; das Ergebnis ist kein Test der ESPHome-Firmware.

## 3. Generator verwenden

1. `einrichten.html` auf der GitHub-Pages-Seite öffnen. Du kannst die HTML-Datei auch lokal im Browser öffnen.
2. SuperSense, SmartShunt, SmartSolar MPPT und/oder IP22 auswählen. Ohne diese Geräte erhältst du die BLE-/Shelly-Basis. Die sechs Startkacheln bleiben erhalten.
3. Den Namen des ESPHome-Geräts eintragen, beispielsweise `camper-control`.
4. Für ausgewählte Geräte die **Bluetooth-MAC** eintragen. Victron benötigt außerdem den korrekten **32-stelligen BLE-Bindkey** aus der Victron-App, nicht den WLAN-Schlüssel.
5. Falls gewünscht, kurze Überschriften der vier Hauptkacheln vergeben. Diese ändern den Titel auf der Startseite, nicht die Protokoll-Unterstützung.
6. **Vollständiges ESPHome-ZIP** herunterladen. Es enthält `camper-control.yaml`, die persönliche `secrets.yaml`, eine Kurzanleitung und alle benötigten PNGs.
7. Später bei gleicher Gerätekombination kann **Nur YAML für Update** verwendet werden; die bestehende `secrets.yaml` und die PNGs bleiben dann vorhanden. Bei Wechsel der ausgewählten Hardware können neue Schlüssel hinzukommen.

**Achtung:** Das ZIP mit deinen echten Schlüsseln ist privat. Nicht in ein öffentliches GitHub-Repository hochladen oder weitergeben.

## 4. ESPHome-Dateien installieren

1. ZIP entpacken und alle Dateien in denselben ESPHome-Konfigurationsordner kopieren.
2. Kontrollieren, dass die YAML auf die PNG-Dateien im selben Ordner verweist und die benötigten Schlüssel in `secrets.yaml` stehen.
3. In ESPHome die `camper-control.yaml` prüfen und installieren. Die Konfiguration enthält kein WLAN/API/OTA; für die Übertragung ist **USB** vorgesehen.
4. Nach dem Neustart die sechs Startkacheln kontrollieren. Fehlende Geräte zeigen `--`, aber sollen den Start nicht verhindern.
5. Unter **Einstellungen → Tankgröße** das tatsächliche Tankvolumen festlegen. Der Wert `2500` für die SuperSense-Vollreferenz stammt aus einem Kanister-Test und ist für einen eingebauten Wohnmobiltank **nicht automatisch richtig**.
6. Unter **Einstellungen → SuperSense Diagnose** BLE-Daten und Aktivierung prüfen; die Startsequenz wird beim Verbinden gesendet.
7. Unter **Einstellungen → Victron Geräte** kontrollieren, welche Geräte tatsächlich gültige Daten liefern.

**Fehlermeldung zu `globals` oder `id(...)`:** Den tatsächlich gespeicherten vollständigen YAML-Inhalt mit der erzeugten Variante vergleichen und nicht nur einzelne Abschnitte ersetzen. Insbesondere darf jede globale ID nur einmal vorkommen.

## 5. Shelly BLU H&T einrichten

1. Shelly aktivieren und sicherstellen, dass unverschlüsselte BTHome-v2-Werbesignale gesendet werden.
2. Auf der Startseite das Hamburger-Menü öffnen und **Klimasensoren** wählen.
3. Bluetooth-Geräteliste öffnen und nach dem Shelly suchen. Falls kein Name auftaucht, Geräte anhand der Bluetooth-MAC zuordnen.
4. Den erkannten Sensor als **Innen** zuordnen. Innen zeigt Temperatur und Luftfeuchtigkeit.
5. Einen zweiten Shelly als **Außen** zuordnen. Außen zeigt die Temperatur. Den Außensensor schattig und spritzwassergeschützt montieren.
6. Nach dem Zuordnen auf der Startseite kontrollieren, dass echte Temperaturen und Luftfeuchtewerte erscheinen. Bei fehlenden oder verschlüsselten Signalen bleibt `--` stehen.

Die Shelly-Zuordnung ist unabhängig von den vier auswählbaren Hauptmessgeräten im Generator.

## 6. Anzeigen verstehen

| Seite | Messwerte / Funktion | Besonderheit |
|---|---|---|
| Startseite | Wasser, Batterie, Solar, Ladegerät, Innen, Außen | Sechs gleich große Kacheln |
| Frischwasser | Prozent, Liter, Tankgrafik, Tankgröße, Verbrauch, Restreichweite | Vertikale Füllung im Tank |
| Batterie | SOC %, Spannung V, Strom A, verbrauchte Ah | Ah-Zähler des SmartShunt, nicht 24-h-Verbrauch |
| Solar | PV-Leistung W, Ladestrom A, Batteriespannung V, Tagesertrag kWh, Status | Tagesertrag direkt aus SmartSolar |
| Ladegerät | DC-Leistung W, Spannung V, Strom A, Ladestatus | Victron-BLE-Daten erforderlich |
| Verbrauch | Batteriefluss W, Wasserverbrauch L, Solarertrag kWh, Ah, Reichweite | Batteriefluss ist Netto-Batterieleistung |
| Meldungen | Aktive Warnungen und letzte 20 Ereignisse | Verlauf nur im RAM |
| Bluetooth-Umgebung | BLE-Name, MAC, Empfangsstärke (RSSI in dBm) | Max. 30 erkannte BLE-Adressen, nicht Classic Bluetooth |
| Einstellungen | Tankgröße, Diagnose, Victron, Warnschwellen, Helligkeit | Warnschwellen gelten auf Wasser/Batterie |

## 7. Wasserverbrauch und Reichweite

SuperSense meldet einen Füllstand. Die Software berechnet daraus Liter anhand der eingestellten Tankgröße. Entnahmen werden über 15-Minuten-Zeitfenster summiert; Nachfüllen wird getrennt behandelt. Eine 24-Stunden-Aussage braucht eine ausreichend lange gültige Historie. Aus dem ermittelten Verbrauch pro Tag wird die Restreichweite geschätzt. Sie kann bei schwankendem Verbrauch stark abweichen. Nach Neustarts und längeren Messlücken ist die Historie leer.

Die Wassertemperatur wird vom derzeitigen Sensor-Setup nicht geliefert; darum steht `-- °C`.

## 8. Meldungen und Warnschwellen

Wasser- und Batteriewarnungen nutzen die in den Einstellungen gesetzten Grenzwerte. Fehler am Datenempfang werden erst dann erfasst, wenn vorher überhaupt Messwerte verfügbar waren. Der Ereignisverlauf umfasst maximal 20 Zustandsänderungen und liegt im RAM. Nach einem Neustart ist er leer. Ein Gerät bei fehlender Verbindung erzeugt keine erfundenen Messwerte.

## 9. Sicherheit, Aktualisierung und Fehlerbehebung

- `secrets.yaml` immer privat halten. `secrets.example.yaml` enthält nur Beispielwerte und darf veröffentlicht werden.
- Beim ersten Update eine Sicherung der funktionierenden YAML und der persönlichen `secrets.yaml` anlegen.
- Bei einer neuen Version grundsätzlich alle neu hinzugekommenen PNG-Dateien neben die YAML legen.
- USB-Verbindung zum Flashen verwenden, da die aktuelle Konfiguration kein OTA/WLAN enthält.
- SuperSense: Wenn Messwerte fehlen, zuerst MAC, Verbindung, GATT-Startbefehl und SuperSense-Diagnose überprüfen.
- Victron: MAC, Bindkey, Stromversorgung des Victron-Geräts und Empfang prüfen.
- Shelly: Auf unverschlüsselte BTHome-v2-Daten und die richtige MAC-Zuordnung achten.
- BLE-Umgebungsliste zeigt nur BLE-Werbesender; auch bei einer laufenden GATT-Verbindung muss ein Gerät nicht ständig in der Liste erscheinen.
- Kalibrierung der Wasser-Liter und die Hardwarekompatibilität müssen individuell geprüft werden.

## 10. Projektdateien und GitHub Pages

- `index.html`: öffentliche Projektseite und Einstieg.
- `einrichten.html`: lokaler ESPHome-Generator mit 16 Gerätekombinationen.
- `demo.html`: Bildgalerie der Funktionen.
- `firmware/camper-control.yaml`: aktuelle volle Grundkonfiguration mit sieben `!secret`-Verweisen.
- `firmware/*.png`: benötigte Grafiken im selben Ordner wie die YAML.
- `assets/vorschau`: aktuelle Softwarebilder als PNG.
- `assets/vorschau_jpg`: aktuelle Softwarebilder als JPG.
- `README.md`: GitHub-Startdokumentation.

Für GitHub Pages unter **Settings → Pages** Branch `main`, Ordner `/(root)` auswählen und die Dateien im Repository-Hauptverzeichnis hochladen. Danach funktioniert `https://huehnerfluesterer.github.io/camper-control/`, sofern das Repository unter diesem Namen öffentlich bereitgestellt ist und GitHub Pages aktiviert wurde.
