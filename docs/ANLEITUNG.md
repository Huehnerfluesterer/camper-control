# Camper Control 3.6.11 – Installations- und Bedienungsanleitung

**Geltungsbereich:** GUITION-4848S040, ESP32-S3, 480 × 480 Pixel. Stand: Version 3.6.11, 9. Dezember 2026. Benötigt **ESPHome 2026.7.0 oder neuer**. Hauptkonfiguration und alle 24 Generatorvarianten werden automatisch über GitHub Actions kompiliert; ein Praxistest aller Gerätekombinationen auf echter Hardware steht noch aus.

![Camper Control – aktuelles Logo](../assets/branding/camper-control-logo-pdf.jpg){ width=94% }

**Logo:** Wohnmobil mit Vierfeldanzeige und Bluetooth-Symbol, Stand 4. Dezember 2026. Auf dem 480×480-Display kommt eine kompakte Schriftzug-Variante zum Einsatz.

## 1. Was wird benötigt?

- GUITION-4848S040 mit ESP32-S3, USB-Datenkabel und ein Computer mit **ESPHome 2026.7.0 oder neuer**.
- Für Wasser: SuperSense SSBT (Bluetooth-MAC-Adresse).
- Für Batterie: Victron SmartShunt (Bluetooth-MAC und 32-stelliger BLE-Schlüssel) **oder** eine Batterie mit JBD-BMS (Xiaoxiang-App, z. B. Basen Green, Redodo; nur Bluetooth-MAC).
- Für Solar: Victron SmartSolar MPPT (Bluetooth-MAC und 32-stelliger BLE-Schlüssel).
- Für Ladegerät: Victron Blue Smart Ladegerät mit Bluetooth (Bluetooth-MAC und 32-stelliger BLE-Schlüssel). Entwickelt für IP22; IP65/IP67 voraussichtlich kompatibel, aber nicht getestet. Ladebooster (Orion) werden nicht unterstützt.
- Optional: ein oder zwei Shelly BLU H&T für Innen- und Außentemperatur und Innenluftfeuchtigkeit; unverschlüsselte BTHome-v2-Werbesignale sind erforderlich.
- Internetzugang auf dem Build-Computer beim ersten Kompilieren (Victron-Komponente aus diesem Repository und Schriftarten).

## Neu in den Versionen 3.6.5 bis 3.6.11

- **3.6.11:** Batterie wahlweise über ein JBD-BMS (Xiaoxiang) statt SmartShunt; eigenes Logo im Einrichtungsassistenten.
- **3.6.10:** Batterieseite mit Füllstandsgrafik im Batteriesymbol; Batterie- und Wasserseite färben Füllung und Prozentwert gelb/rot nach den Warnschwellen, die Batterieseite zeigt zusätzlich eine Warnbox.
- **3.6.9:** Die Startseite zeigt nur Kacheln für ausgewählte Geräte (plus Innen und Außen) und verteilt sie größer.
- **3.6.8:** Stromsparen: Dimmen nach 15 s, Beleuchtung aus nach 45 s ohne Berührung.
- **3.6.7:** Seite *Warnschwellen* neu gestaltet: runde „–“/„+“-Tasten, Wert in der Mitte, sofortige Anzeige, Gedrückthalten zählt weiter.
- **3.6.6:** Tankkalibrierung am Display, Systemdiagnose-Seite, Frost- und Shelly-Batteriewarnung, automatischer Build über GitHub Actions, korrigierte Victron-Komponente.
- **3.6.5:** Bluetooth-Korrekturen (sichere Geräteauswahl, Shelly-Erkennung, robustere Auswertung), Logs über die USB-C-Buchse, neues Bildformat für ESPHome ab 2026.7.

Alle Details stehen im [CHANGELOG](../CHANGELOG.md).

## 2. Die Oberfläche

Die Bilder in dieser Anleitung sind Softwarevorschauen. Startseite, Einstellungen und die neuen Seiten sind aus der Firmware-Konfiguration von 3.6.9 nachgezeichnet (mit Beispielwerten); die Messwertseiten stammen aus einem früheren Stand, sehen aber unverändert aus.

### Startseite

![Startseite](../assets/vorschau_jpg/startseite-6-kacheln.jpg){ width=70% }

Mit allen vier Geräten zeigt die Startseite sechs Kacheln: **Wasser**, **Batterie**, **Solar**, **Ladegerät**, **Innen** und **Außen**. Wurden im Generator weniger Geräte gewählt, erscheinen nur deren Kacheln sowie Innen und Außen; sie werden größer verteilt, bei ungerader Anzahl ist die letzte Kachel breit.

![Startseite für alle 16 Gerätekombinationen (nachgezeichnet)](../assets/vorschau/startseite-alle-16-varianten.png){ width=100% }

Die Übersicht ist aus der Konfiguration nachgezeichnet und zeigt Beispielwerte. Durch Antippen öffnet sich die jeweilige Detailseite beziehungsweise die Klimasensor-Einrichtung. Nicht konfigurierte oder nicht erreichbare Sensoren erscheinen als `--`.

Oben links befindet sich **nur auf der Startseite** das Hamburger-Menü. Es enthält **Verbrauch**, **Meldungen**, **Klimasensoren** und **Einstellungen**. Das Bluetooth-Symbol oben rechts öffnet die BLE-Geräteliste. Auf den Unterseiten führt der Zurück-Pfeil zur übergeordneten Ansicht.

### Frischwasser

![Frischwasser](../assets/vorschau_jpg/frischwasser.jpg){ width=62% }

Die Frischwasserseite zeigt den Füllstand in **Prozent** und **Liter**. Die Tankfüllung wird **von unten nach oben** innerhalb der Tankkontur dargestellt. Zusätzlich werden Tankgröße, Restreichweite, Wassertemperatur und Verbrauch angezeigt.

### Batterie

![Batterie](../assets/vorschau_jpg/batterie.jpg){ width=62% }

Die Batterieseite zeigt Ladezustand (%) mit Füllstandsgrafik im Batteriesymbol, Spannung (V), Strom (A) und verbrauchte Kapazität (Ah). Ab der gelben bzw. roten Warnschwelle färben sich Grafik und Prozentwert entsprechend, und unten erscheint eine Warnbox. Die Ah-Angabe stammt vom SmartShunt-Zähler und ist **kein** automatischer 24-h-Verbrauch.

### Solar

![Solar](../assets/vorschau_jpg/solar.jpg){ width=62% }

Die Solarseite zeigt PV-Leistung (W), Ladestrom (A), Batteriespannung (V), Tagesertrag (kWh) und Ladestatus. Der Tagesertrag wird direkt aus dem SmartSolar-MPPT übernommen.

### Ladegerät

![Ladegerät](../assets/vorschau_jpg/ladegeraet.jpg){ width=62% }

Die Ladegeräteseite zeigt DC-Ladeleistung (W), Ladespannung (V), Ladestrom (A) und Ladestatus.

### Einstellungen

![Einstellungen](../assets/vorschau_jpg/einstellungen.jpg){ width=62% }

Die Einstellungsseite enthält **System · Version** (öffnet die Systemdiagnose), **Tankgröße**, **SuperSense Diagnose** (mit Tankkalibrierung), **Victron Geräte** und **Warnschwellen** sowie die Tasten **Tag** und **Nacht**.

**Helligkeit und Stromsparen:** Aktiv leuchtet das Display mit 80 % (Tag) bzw. 30 % (Nacht). Nach **15 Sekunden** ohne Berührung wird es stark gedimmt, nach **45 Sekunden** schaltet sich die Beleuchtung ganz ab. Messwerte, Warnungen und Verbrauchshistorie laufen im Hintergrund weiter. Ein Tippen weckt das Display wieder. WLAN ist in dieser Konfiguration nicht aktiv, der Funkteil arbeitet nur für Bluetooth.

## Browser-Demo ohne Hardware ausprobieren

Öffne im Browser [`demo.html`](../demo.html) oder über GitHub Pages die **interaktive Display-Demo**. Du kannst die Startkacheln, die vier Hamburger-Einträge und die Unterseiten ausprobieren. Rechts befinden sich Schieberegler für simulierte Wasser-, Strom-, Solar- und Klimawerte sowie verschiedene Warnszenarien. Es werden **keine echten Bluetooth-Geräte** verwendet; das Ergebnis ist kein Test der ESPHome-Firmware. Die neuen Seiten aus 3.6.6/3.6.7 (Tankkalibrierung, Systemdiagnose, neue Warnschwellen) sind in der Demo noch nicht enthalten.

## 3. Generator verwenden

1. `einrichten.html` auf der GitHub-Pages-Seite öffnen. Du kannst die HTML-Datei auch lokal im Browser öffnen.
2. SuperSense, Batterie, SmartSolar MPPT und/oder Blue-Smart-Ladegerät auswählen. Bei **Batterie** die Quelle wählen: **Victron SmartShunt** (MAC und BLE-Schlüssel) oder **JBD-BMS (Xiaoxiang)** (nur MAC). Ohne diese Geräte erhältst du die BLE-/Shelly-Basis. Die Startseite zeigt nur die ausgewählten Geräte sowie Innen und Außen.
3. Den Namen des ESPHome-Geräts eintragen, beispielsweise `camper-control`.
4. Für ausgewählte Geräte die **Bluetooth-MAC** eintragen. Victron benötigt außerdem den korrekten **32-stelligen BLE-Bindkey** aus der Victron-App, nicht den WLAN-Schlüssel.
5. Falls gewünscht, kurze Überschriften der vier Hauptkacheln vergeben. Diese ändern den Titel auf der Startseite, nicht die Protokoll-Unterstützung.
6. Optional unter **Eigenes Logo** eine Bilddatei wählen (PNG, JPG, SVG oder WebP). Der Assistent passt sie ohne Verzerrung auf 220 × 52 Pixel (Startseite) und 166 × 40 Pixel (Unterseiten) an und zeigt eine Vorschau auf dunklem Grund. Bei Logos auf weißem Grund **Weißen Hintergrund entfernen** anhaken. Am besten wirken breite Logos mit transparentem Hintergrund und hellen Farben. Das Bild wird nur im Browser verarbeitet und nicht hochgeladen.
7. **Vollständiges ESPHome-ZIP** herunterladen. Es enthält `camper-control.yaml`, die persönliche `secrets.yaml`, eine Kurzanleitung und alle benötigten PNGs.
8. Für spätere Updates bei gleicher Gerätekombination **Nur YAML für Update** verwenden. Dabei denselben Gerätenamen und dieselben Kachelnamen eintragen; die bestehende `secrets.yaml` und die PNGs bleiben unverändert. Ist ein eigenes Logo gewählt, kommt stattdessen ein kleines ZIP mit der YAML und den beiden Logo-Dateien (`camper_logo_home.png`, `camper_logo_small.png`); diese ersetzen die vorhandenen Dateien im ESPHome-Ordner. Für ein späteres Update mit eigenem Logo das Bild erneut auswählen.

**Achtung:** Das ZIP mit deinen echten Schlüsseln ist privat. Nicht in ein öffentliches GitHub-Repository hochladen oder weitergeben.

## 4. ESPHome-Dateien installieren

1. ZIP entpacken und alle Dateien in denselben ESPHome-Konfigurationsordner kopieren.
2. Kontrollieren, dass die YAML auf die PNG-Dateien im selben Ordner verweist und die benötigten Schlüssel in `secrets.yaml` stehen.
3. In ESPHome die `camper-control.yaml` prüfen und per **USB** installieren. Die Konfiguration enthält kein WLAN/API/OTA. Die Warnung zu GPIO19/GPIO20 und USB-Serial-JTAG ist bei diesem Board erwartbar und kann ignoriert werden.
4. Nach dem Neustart die Startkacheln kontrollieren. Ausgewählte Geräte ohne Empfang zeigen `--`, verhindern aber den Start nicht.
5. Unter **Einstellungen → Tankgröße** das tatsächliche Tankvolumen festlegen.
6. Unter **Einstellungen → SuperSense Diagnose → Tank kalibrieren** den Wasserstand auf den eingebauten Tank abstimmen (siehe Kapitel 5).
7. Unter **Einstellungen → Victron Geräte** kontrollieren, welche Geräte tatsächlich gültige Daten liefern.

**Fehlermeldung zu `globals` oder `id(...)`:** Den tatsächlich gespeicherten vollständigen YAML-Inhalt mit der erzeugten Variante vergleichen und nicht nur einzelne Abschnitte ersetzen. Insbesondere darf jede globale ID nur einmal vorkommen.

## 5. Tank kalibrieren

Die Werkswerte (Leer 0, Voll 2500) stammen aus einem Kanister-Test und passen selten genau zu einem eingebauten Wohnmobiltank.

![Tank kalibrieren](../assets/vorschau_jpg/tank_kalibrieren.jpg){ width=55% }

1. **Einstellungen → SuperSense Diagnose → Tank kalibrieren** öffnen. Oben steht der aktuelle SuperSense-Rohwert mit seinem Alter.
2. Tank vollständig leeren und etwa 1 Minute warten, bis der Wert stabil ist. Dann **LEER übernehmen** 2 Sekunden gedrückt halten.
3. Tank ganz füllen, wieder etwa 1 Minute warten und **VOLL übernehmen** 2 Sekunden gedrückt halten.
4. Ohne aktuellen Messwert (älter als 90 Sekunden) oder wenn Leer und Voll weniger als 100 Einheiten auseinanderliegen, wird nichts gespeichert; die Seite zeigt den Grund an.
5. Die Werte bleiben nach einem Neustart erhalten. **Werkswerte** (2 Sekunden halten) stellt 0 / 2500 wieder her. Nach jeder Kalibrierung beginnt die Verbrauchsbilanz neu.

## 6. Shelly BLU H&T einrichten

1. Shelly aktivieren und sicherstellen, dass unverschlüsselte BTHome-v2-Werbesignale gesendet werden.
2. Auf der Startseite das Hamburger-Menü öffnen und **Klimasensoren** wählen.
3. **Bluetooth-Geräte auswählen** öffnen. Shelly-Sensoren stehen **ganz oben** in der Liste (Beispiel: die ersten beiden Einträge im Bild unten), mit ihrem Namen oder als „BTHome-Sensor“. Ein Druck auf die Shelly-Taste sendet sofort ein Signal.
4. Den Sensor antippen und als **Innen** zuordnen. Innen zeigt Temperatur und Luftfeuchtigkeit.
5. Einen zweiten Shelly als **Außen** zuordnen. Außen zeigt die Temperatur und liefert die Frostwarnung. Den Außensensor schattig und spritzwassergeschützt montieren.
6. Auf der Startseite kontrollieren, dass Temperaturen und Luftfeuchte erscheinen. Bei fehlenden oder verschlüsselten Signalen bleibt `--` stehen.

![Bluetooth-Liste mit Shelly-Sensoren oben (Beispieladressen)](../assets/vorschau_jpg/ble_scan.jpg){ width=55% }

Die Bluetooth-Liste arbeitet ausschließlich mit **passivem** Scan. Geräte, die ihren Namen nur auf aktive Anfrage senden, erscheinen als „Ohne Namen“; die Zuordnung funktioniert trotzdem über die MAC-Adresse.

### JBD-BMS (Xiaoxiang) statt SmartShunt

Batterien mit eingebautem JBD-BMS lassen sich direkt auslesen. Im Einrichtungsassistenten bei *Batterie* **JBD-BMS (Xiaoxiang)** wählen und die Bluetooth-MAC des BMS eintragen. Die MAC steht in der Xiaoxiang-App in den Geräteinformationen oder in der Bluetooth-Liste am Display (Name meist „xiaoxiang“ oder „SP…“).

- Das Display baut eine dauerhafte Bluetooth-Verbindung zum BMS auf und fragt es alle 5 Sekunden ab (Komponente `syssi/esphome-jbd-bms`, Version 2.6.0).
- Ladezustand, Spannung und Strom kommen direkt vom BMS; „verbrauchte Ah“ ist Restkapazität minus Nennkapazität.
- Das BMS erlaubt meist nur eine Bluetooth-Verbindung: Solange das Display verbunden ist, kann die Xiaoxiang-App am Handy nicht gleichzeitig verbinden.
- Fehlen Daten länger als 40 Sekunden, zeigt die Kachel `--` und die Meldungszentrale „Batterie-BMS ohne Daten“.

## 7. Anzeigen verstehen

| Seite | Messwerte / Funktion | Besonderheit |
|---|---|---|
| Startseite | Ausgewählte Geräte sowie Innen und Außen | Kachelgröße passt sich der Anzahl an |
| Frischwasser | Prozent, Liter, Tankgrafik, Tankgröße, Verbrauch, Restreichweite | Zwei-Punkt-Kalibrierung |
| Batterie | SOC %, Spannung V, Strom A, verbrauchte Ah | SmartShunt: Ah-Zähler; JBD-BMS: Rest- minus Nennkapazität; jeweils nicht 24-h-Verbrauch |
| Solar | PV-Leistung W, Ladestrom A, Batteriespannung V, Tagesertrag kWh, Status | Tagesertrag direkt aus SmartSolar |
| Ladegerät | DC-Leistung W, Spannung V, Strom A, Ladestatus | Victron-BLE-Daten erforderlich |
| Verbrauch | Batteriefluss W, Wasserverbrauch L, Solarertrag kWh, Ah, Reichweite | Batteriefluss ist Netto-Batterieleistung |
| Meldungen | Bis zu 7 aktive Warnungen, letzte 20 Ereignisse | Verlauf nur im RAM |
| Bluetooth-Umgebung | BLE-Name, MAC, Empfangsstärke (dBm) | Max. 30 Adressen, Shelly oben, passiver Scan |
| Einstellungen | System, Tankgröße, Diagnose, Victron, Warnschwellen, Helligkeit | Warnschwellen für Wasser und Batterie |
| Tank kalibrieren | Rohwert, Leer-/Vollwert | Tasten 2 Sekunden halten |
| System | Laufzeit, Neustartgrund, Speicher, Loop-Zeit, BLE-Pakete/min, SuperSense | Aktualisierung alle 10 Sekunden |

## 8. Wasserverbrauch und Reichweite

SuperSense meldet einen Füllstand. Die Software rechnet ihn über die Kalibrierung (Leer- und Vollwert) und die eingestellte Tankgröße in Liter um. Entnahmen werden über 15-Minuten-Zeitfenster summiert; Nachfüllen wird getrennt behandelt. Eine 24-Stunden-Aussage braucht eine ausreichend lange gültige Historie. Aus dem ermittelten Verbrauch pro Tag wird die Restreichweite geschätzt; sie kann bei schwankendem Verbrauch stark abweichen. Nach einem Neustart, einer Änderung der Tankgröße oder einer Kalibrierung beginnt die Historie neu. Messlücken über 15 Minuten werden überbrückt, ohne die Historie zu löschen.

Die Wassertemperatur wird vom derzeitigen Sensor-Setup nicht geliefert; darum steht `-- °C`.

## 9. Meldungen und Warnschwellen

![Warnschwellen](../assets/vorschau_jpg/settings_warn.jpg){ width=55% }

**Warnschwellen einstellen:** *Einstellungen → Warnschwellen.* Für Frischwasser (Liter) und Batterie (Prozent) gibt es je eine gelbe und eine rote Schwelle. Mit den runden Tasten **–** und **+** ändert sich der Wert sofort; gedrückt halten zählt schnell weiter. Gelb bleibt immer oberhalb von Rot. Die Werte bleiben nach einem Neustart erhalten.

**Automatische Warnungen:**

| Warnung | Gelb | Rot | Entwarnung |
|---|---|---|---|
| Frischwasser | bis Gelb-Schwelle | bis Rot-Schwelle | über der Schwelle |
| Batterie | ab Gelb-Schwelle | ab Rot-Schwelle | über der Schwelle |
| Frost (Außensensor) | ≤ 3 °C | ≤ 0 °C | 1 °C über der Schwelle |
| Shelly-Batterie innen/außen | ≤ 15 % | ≤ 5 % | ab 25 % |
| SuperSense / SmartShunt bzw. Batterie-BMS ohne Daten | nach Datenausfall | – | sobald wieder Daten kommen |

Datenausfälle werden erst gemeldet, wenn vorher überhaupt Messwerte verfügbar waren. Wird ein Shelly gelöst, verschwinden seine Warnungen ohne Meldung. Der Ereignisverlauf umfasst maximal 20 Zustandsänderungen, liegt im RAM und ist nach einem Neustart leer.

## 10. Diagnose, Sicherheit und Fehlerbehebung

![Systemdiagnose mit Beispielwerten](../assets/vorschau_jpg/system.jpg){ width=55% }

- **Systemdiagnose:** *Einstellungen → System · Version.* Rote Werte bei „Heap frei“ (unter 20 kB) oder „Loop-Zeit“ (über 500 ms) sowie 0 BLE-Pakete pro Minute deuten auf ein Problem hin. Bei einem Hänger nach dem Neustart diese Seite fotografieren.
- **Logs:** Das ESPHome-Protokoll kommt über die USB-C-Buchse. Jede Minute erscheint eine Zeile mit dem Tag `diag` (freier Speicher), nach jedem Start der letzte Reset-Grund. Diese Zeilen bei Problemen mitschicken.
- `secrets.yaml` immer privat halten. `secrets.example.yaml` enthält nur Beispielwerte und darf veröffentlicht werden.
- Vor jedem Update die funktionierende YAML und die persönliche `secrets.yaml` sichern.
- Bei einer neuen Version alle neu hinzugekommenen PNG-Dateien neben die YAML legen (seit 3.6.4 sind keine hinzugekommen).
- SuperSense: Wenn Messwerte fehlen, zuerst MAC, Verbindung und die SuperSense-Diagnose überprüfen.
- Victron: MAC, Bindkey, Stromversorgung des Victron-Geräts und Empfang prüfen.
- Shelly: Auf unverschlüsselte BTHome-v2-Daten und die richtige MAC-Zuordnung achten.
- Die BLE-Liste zeigt nur BLE-Werbesender; ein per GATT verbundenes Gerät muss nicht ständig in der Liste erscheinen.

## 11. Projektdateien und GitHub

- `index.html`: öffentliche Projektseite und Einstieg.
- `einrichten.html`: ESPHome-Generator mit 16 Gerätekombinationen.
- `demo.html`: interaktive Display-Demo mit simulierten Werten.
- `firmware/camper-control.yaml`: vollständige Konfiguration mit allen vier Geräten.
- `firmware/*.png`: benötigte Grafiken im selben Ordner wie die YAML.
- `components/victron_ble/`: korrigierte Kopie der Victron-Komponente (Herkunft und Lizenz in `HERKUNFT.md`).
- `tools/` und `.github/workflows/firmware-build.yml`: automatischer Build und Konsistenzprüfung.
- `assets/vorschau`, `assets/vorschau_jpg`: Softwarebilder.
- `README.md`: GitHub-Startdokumentation, `CHANGELOG.md`: Änderungen je Version.

Für GitHub Pages unter **Settings → Pages** Branch `main`, Ordner `/(root)` auswählen. Danach ist die Seite unter `https://huehnerfluesterer.github.io/camper-control/` erreichbar. Bei jeder Änderung an Firmware, Generator oder Komponenten baut GitHub Actions alle 17 Konfigurationen; das Abzeichen im README zeigt das Ergebnis.
