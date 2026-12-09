#!/usr/bin/env python3
"""Prueft, dass Hauptkonfiguration, Generatorvorlagen und Einrichtungsassistent zusammenpassen.

1. Die in einrichten.html eingebetteten Vorlagen sind identisch mit generator/templates.json.
2. Variante 15 (alle Geraete) entspricht firmware/camper-control.yaml
   (Kommentarzeilen und Kachel-Platzhalter ausgenommen).
3. Alle PNG-Dateien, die eine Vorlage braucht, liegen in firmware/ und im Assistenten.
4. Projektseite, Assistent und Demo nennen dieselbe Version wie die Firmware.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

templates = json.loads((ROOT / "generator" / "templates.json").read_text(encoding="utf-8"))
html = (ROOT / "einrichten.html").read_text(encoding="utf-8")

m = re.search(r'<script type="application/json" id="templates">(.*?)</script>', html, re.S)
if not m or json.loads(m.group(1)) != templates:
    errors.append("einrichten.html: eingebettete Vorlagen weichen von generator/templates.json ab")

assets = json.loads(re.search(r'id="assethex">(.*?)</script>', html, re.S).group(1))


def normalize(text: str) -> list[str]:
    text = text.replace("__ESPHOME_NAME__", "camper-control")
    for placeholder, value in {"__NAME_WATER__": "WASSER", "__NAME_BATTERY__": "BATTERIE",
                               "__NAME_SOLAR__": "SOLAR", "__NAME_CHARGER__": "LADEGERÄT"}.items():
        text = text.replace(f'"{placeholder}"', value)
    return [line for line in text.splitlines() if not line.startswith("#")]


main = (ROOT / "firmware" / "camper-control.yaml").read_text(encoding="utf-8")
if normalize(templates["15"]) != normalize(main):
    errors.append("Variante 15 weicht inhaltlich von firmware/camper-control.yaml ab")

for key, yaml in templates.items():
    for png in set(re.findall(r"file:\s*\"?([\w\-]+\.png)", yaml)):
        if not (ROOT / "firmware" / png).exists():
            errors.append(f"Variante {key}: {png} fehlt in firmware/")
        if png not in assets:
            errors.append(f"Variante {key}: {png} fehlt im Einrichtungsassistenten")

# 4. Versionsangaben auf den Webseiten entsprechen der Firmware-Version
fw_version = re.search(r"System · Version (\d+\.\d+\.\d+)", main).group(1)
pages = {"einrichten.html": html[:html.index('id="templates"')] + html[html.index("</script>", html.index('id="templates"')):],
         "index.html": (ROOT / "index.html").read_text(encoding="utf-8"),
         "demo.html": (ROOT / "demo.html").read_text(encoding="utf-8")}
for page, text in pages.items():
    text = re.sub(r"camper-control-\d+\.\d+\.\d+-[\w-]+\.(?:jpg|png)", "", text)  # Bilddateinamen ausnehmen
    for v in sorted(set(re.findall(r"(?<![\d.])3\.\d+\.\d+(?![\d.])", text))):
        if v != fw_version:
            errors.append(f"{page}: Versionsangabe {v} statt {fw_version}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(templates)} Varianten, Assistent und Hauptkonfiguration konsistent")
