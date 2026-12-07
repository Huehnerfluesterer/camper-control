# victron_ble – angepasste Kopie

Diese Komponente stammt von **Fabian Schmidt**:
https://github.com/Fabian-Schmidt/esphome-victron_ble (Lizenz: GNU GPL v3, siehe `LICENSE`).

## Warum eine Kopie?

Der Stand im Original-Repository (Commit `3e317e6`, Juni 2025) lässt sich mit ESPHome ab 2026.5
nicht mehr kompilieren: `victron_ble.h` verwendet `str_snprintf()`, das ESPHome in die Datei
`esphome/core/alloc_helpers.h` verschoben hat und nicht mehr automatisch einbindet.
Fehlerbild im Build: `'str_snprintf' was not declared in this scope`.

Upstream gibt es dafür mehrere offene Pull Requests (#148, #149, #150), die noch nicht übernommen sind.

## Einzige Änderung gegenüber dem Original

Übernommen aus Pull Request #148 (Commit `e9e126c`), `victron_ble.h`:

```cpp
#if __has_include("esphome/core/alloc_helpers.h")
#include "esphome/core/alloc_helpers.h"  // str_snprintf lives here since ESPHome 2026.5
#endif
```

Sonst ist der Code unverändert. Die Ergänzung ist auch mit älteren ESPHome-Versionen verträglich.

## Zurück zum Original

Sobald das Original-Repository die Korrektur enthält, kann in `camper-control.yaml` wieder
`source: github://Fabian-Schmidt/esphome-victron_ble` eingetragen und dieser Ordner gelöscht werden.
