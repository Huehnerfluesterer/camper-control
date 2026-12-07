# Camper Control 3.6.4 – kleineres Luftfeuchtesymbol

Auf der Startseite hat die Kachel **INNEN** neben der Luftfeuchtigkeit ein eigenes **26 × 26 Pixel** großes Tropfensymbol. Bisher waren es 42 × 42 Pixel. Positioniert bei x=27, y=94 innerhalb der Kachel; Prozentangabe und Temperatur bleiben unverändert.

Neue Bilddatei: `tc_icon_humidity_small.png`. Alle anderen Wasser-Tropfensymbole bleiben unverändert. Die Änderung ist in allen 16 Generatorvarianten enthalten.

**Installation:** Neue YAML und die zusätzliche PNG-Datei in den ESPHome-Ordner kopieren und Firmware neu flashen. `secrets.yaml` unverändert lassen. Keine vollständige ESPHome-Kompilierung durchgeführt.
