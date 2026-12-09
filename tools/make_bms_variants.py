#!/usr/bin/env python3
"""Erzeugt aus den Generatorvorlagen mit SmartShunt die Varianten mit JBD-BMS (Xiaoxiang) als Batteriequelle.

Fuer jede Vorlage mit gesetztem Batterie-Bit (Maske & 1) entsteht eine Vorlage "<maske>b":
- SmartShunt-Eintrag aus victron_ble entfernt (bei Bedarf der ganze Block und die Victron-Komponente),
- JBD-BMS ueber ble_client + jbd_bms_ble (externe Komponente syssi/esphome-jbd-bms, fest auf 2.6.0),
- dieselben Sensor-IDs (battery_soc, battery_voltage, battery_current, battery_consumed), damit Kachel,
  Batterieseite, Warnungen und Verbrauch unveraendert funktionieren.

Aufruf: python tools/make_bms_variants.py   (schreibt generator/templates.json neu)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JBD_SOURCE = "github://syssi/esphome-jbd-bms@2.6.0"

SHUNT_ENTRY = "- id: smartshunt\n  mac_address: !secret 'shunt_mac'\n  bindkey: !secret 'shunt_key'\n"
VICTRON_EXT = ("# 3.6.6: korrigierte Kopie der Victron-Komponente aus diesem Repository (Ordner components/).\n"
               "# Grund: Original laesst sich mit ESPHome >= 2026.5 nicht kompilieren. Details: components/victron_ble/HERKUNFT.md\n"
               "- source: github://Huehnerfluesterer/camper-control@main\n  components:\n  - victron_ble\n  refresh: 1d\n")
JBD_EXT = (f"# JBD-BMS (Xiaoxiang) ueber Bluetooth, fest auf Version 2.6.0 der Komponente von syssi.\n"
           f"- source: {JBD_SOURCE}\n  components:\n  - jbd_bms_ble\n  refresh: 1d\n")
BMS_CLIENT = "- id: bms_ble\n  mac_address: !secret 'bms_mac'\n"
BMS_HUB = ("jbd_bms_ble:\n"
           "# Batterie-BMS (JBD/Xiaoxiang): aktive Bluetooth-Verbindung, Abfrage alle 5 s.\n"
           "- id: bms0\n  ble_client_id: bms_ble\n  update_interval: 5s\n")
SHUNT_SENSORS = """- platform: victron_ble
  victron_ble_id: smartshunt
  id: battery_soc
  name: SmartShunt SOC
  type: STATE_OF_CHARGE
  filters:
  - timeout: 40s
- platform: victron_ble
  victron_ble_id: smartshunt
  id: battery_voltage
  name: SmartShunt Spannung
  type: BATTERY_VOLTAGE
  filters:
  - timeout: 40s
- platform: victron_ble
  victron_ble_id: smartshunt
  id: battery_current
  name: SmartShunt Strom
  type: BATTERY_CURRENT
  filters:
  - timeout: 40s
- platform: victron_ble
  victron_ble_id: smartshunt
  id: battery_consumed
  name: SmartShunt verbrauchte Ah
  type: CONSUMED_AH
  filters:
  - timeout: 40s
"""
BMS_SENSORS = """# JBD-BMS: dieselben IDs wie beim SmartShunt, damit Anzeige und Warnungen gleich bleiben.
- platform: jbd_bms_ble
  jbd_bms_ble_id: bms0
  state_of_charge:
    id: battery_soc
    name: BMS SOC
    filters:
    - timeout: 40s
  total_voltage:
    id: battery_voltage
    name: BMS Spannung
    filters:
    - timeout: 40s
  current:
    id: battery_current
    name: BMS Strom
    filters:
    - timeout: 40s
  capacity_remaining:
    id: bms_capacity_remaining
    name: BMS Restkapazitaet
    internal: true
    filters:
    - timeout: 40s
  nominal_capacity:
    id: bms_nominal_capacity
    name: BMS Nennkapazitaet
    internal: true
# Wie beim SmartShunt: entnommene Ah als negativer Wert (Restkapazitaet minus Nennkapazitaet).
- platform: template
  id: battery_consumed
  name: BMS verbrauchte Ah
  unit_of_measurement: Ah
  accuracy_decimals: 1
  update_interval: 5s
  lambda: |-
    const float rest = id(bms_capacity_remaining).state, nenn = id(bms_nominal_capacity).state;
    if (std::isnan(rest) || std::isnan(nenn) || nenn <= 0.0f) return NAN;
    return rest - nenn;
"""


def rep(s, old, new, where, count=1):
    if s.count(old) != count:
        raise SystemExit(f"{where}: {s.count(old)}x statt {count}x: {old[:70]!r}")
    return s.replace(old, new)


def make_bms(s, key):
    s = rep(s, SHUNT_ENTRY, "", f"{key} victron")
    # Bleibt kein Victron-Geraet uebrig: Block und Komponente entfernen, sonst JBD ergaenzen
    if "\nvictron_ble:\nglobals:\n" in s:
        s = rep(s, "\nvictron_ble:\nglobals:\n", "\nglobals:\n", f"{key} victron leer")
        s = rep(s, VICTRON_EXT, JBD_EXT, f"{key} ext ersetzen")
    else:
        s = rep(s, VICTRON_EXT, VICTRON_EXT + JBD_EXT, f"{key} ext ergaenzen")
    if "\nble_client:\n" in s:
        s = rep(s, "\nble_client:\n", "\nble_client:\n" + BMS_CLIENT, f"{key} ble_client")
    else:
        s = rep(s, "\nglobals:\n", "\nble_client:\n" + BMS_CLIENT + "globals:\n", f"{key} ble_client neu")
    s = rep(s, "\nglobals:\n", "\n" + BMS_HUB + "globals:\n", f"{key} hub")
    s = rep(s, SHUNT_SENSORS, BMS_SENSORS, f"{key} sensoren")
    s = rep(s, '"SmartShunt ohne Daten"', '"Batterie-BMS ohne Daten"', f"{key} alarm1")
    s = rep(s, '"SmartShunt Daten wieder da"', '"BMS-Daten wieder da"', f"{key} alarm2")
    if "smartshunt" in s or "shunt_key" in s or "shunt_mac" in s:
        raise SystemExit(f"{key}: SmartShunt-Reste gefunden")
    return s


def main():
    path = ROOT / "generator" / "templates.json"
    t = json.loads(path.read_text(encoding="utf-8"))
    base = {k: v for k, v in t.items() if not k.endswith("b")}
    out = dict(base)
    for k, v in base.items():
        if int(k) & 1:
            out[k + "b"] = make_bms(v, k)
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(out)} Vorlagen ({len(out) - len(base)} mit JBD-BMS)")


if __name__ == "__main__":
    sys.exit(main())
