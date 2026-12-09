#!/usr/bin/env python3
"""Erzeugt baufertige ESPHome-Ordner fuer die Hauptkonfiguration und die 16 Generatorvarianten.

Aufruf:
  python tools/build_variants.py --variant main --out build
  python tools/build_variants.py --variant 7 --out build
  python tools/build_variants.py --variant all --out build

Jeder Ordner build/<variante>/ enthaelt camper-control.yaml, secrets.yaml (Beispielwerte
aus firmware/secrets.example.yaml) und alle PNG-Dateien. Nur fuer Build-Tests gedacht.
"""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIRMWARE = ROOT / "firmware"
TEMPLATES = ROOT / "generator" / "templates.json"
DEFAULT_NAMES = {
    "__NAME_WATER__": "WASSER",
    "__NAME_BATTERY__": "BATTERIE",
    "__NAME_SOLAR__": "SOLAR",
    "__NAME_CHARGER__": "LADEGERÄT",
}


def render_variant(template: str) -> str:
    yaml = template.replace("__ESPHOME_NAME__", "camper-control")
    for placeholder, value in DEFAULT_NAMES.items():
        yaml = yaml.replace(placeholder, value)
    if "__" in yaml and any(p in yaml for p in ("__NAME_", "__ESPHOME_NAME__")):
        raise SystemExit("Unersetzte Platzhalter in der Vorlage")
    return yaml


def write_variant(name: str, yaml: str, out: Path) -> None:
    target = out / name
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    (target / "camper-control.yaml").write_text(yaml, encoding="utf-8")
    shutil.copy(FIRMWARE / "secrets.example.yaml", target / "secrets.yaml")
    for png in FIRMWARE.glob("*.png"):
        if not png.name.startswith("VORSCHAU_"):
            shutil.copy(png, target / png.name)
    print(f"{target}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", required=True, help="main, 0-15, 1b-15b (JBD-BMS) oder all")
    parser.add_argument("--out", default="build")
    args = parser.parse_args()
    out = Path(args.out)
    templates = json.loads(TEMPLATES.read_text(encoding="utf-8"))
    names = ["main"] + sorted(templates, key=lambda k: (int(k.rstrip("b")), k)) if args.variant == "all" else [args.variant]
    for name in names:
        if name == "main":
            yaml = (FIRMWARE / "camper-control.yaml").read_text(encoding="utf-8")
        else:
            yaml = render_variant(templates[name])
        write_variant(f"variant-{name}", yaml, out)


if __name__ == "__main__":
    main()
