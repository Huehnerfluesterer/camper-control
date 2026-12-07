# Camper Control 3.6.10 auf GitHub veröffentlichen

Die Dateien dieses ZIP sind bereits so organisiert, dass GitHub Pages sie direkt bereitstellen kann.

## Bestehendes Repository aktualisieren

1. Öffne dein Repository `https://github.com/Huehnerfluesterer/camper-control`.
2. Sichere gegebenenfalls den bisherigen Stand über einen Git-Commit oder ein ZIP.
3. Ersetze den alten GitHub-Website- und Firmware-Inhalt durch **den gesamten Inhalt dieses Release-ZIP**. Die Ordnerstruktur muss erhalten bleiben: `index.html`, `einrichten.html`, `demo.html`, `README.md`, `firmware/`, `assets/`, `docs/` usw. gehören in die Wurzel des Repositorys.
4. Alte Dateien aus früheren Betaversionen, deren Bezeichnungen sich auf eine alte Firmware beziehen, möglichst entfernen oder in ein Archivverzeichnis verschieben. Nicht versehentlich als aktuell verlinken.
5. Unter **Settings → Pages** prüfen, dass GitHub Pages aus Branch `main`, Ordner `/(root)` veröffentlicht.
6. Nach der Veröffentlichung diese Links kontrollieren:
   - `https://huehnerfluesterer.github.io/camper-control/`
   - `https://huehnerfluesterer.github.io/camper-control/einrichten.html`
   - `https://huehnerfluesterer.github.io/camper-control/demo.html`
   - `https://huehnerfluesterer.github.io/camper-control/docs/ANLEITUNG.pdf`
7. **Versteckten Ordner `.github/` mit hochladen.** Er enthält den automatischen Firmware-Build. Beim Hochladen über die GitHub-Webseite werden Ordner mit Punkt am Anfang auf manchen Systemen nicht angezeigt (macOS: im Finder `Cmd + Shift + .`). Alternativ die Datei auf GitHub über *Add file → Create new file* unter dem Namen `.github/workflows/firmware-build.yml` anlegen und den Inhalt einfügen.
8. Unter **Actions** prüfen, dass der Workflow „Firmware-Build“ startet. Der erste Lauf dauert länger (Toolchain-Download, ca. 10–20 Minuten je Variante, parallel). Grün bedeutet: alle 17 Konfigurationen kompilieren.
9. Zur Kontrolle im Einrichtungsassistenten eine **Testkonfiguration ohne reale Schlüssel** herunterladen und prüfen, ob die PNG-Dateien und die YAML enthalten sind.

## Sicherheit

**Niemals** eine echte `secrets.yaml` auf GitHub hochladen. Im Release liegt ausschließlich `firmware/secrets.example.yaml` mit Platzhalterwerten. Auch selbst erzeugte ZIP-Pakete können vertrauliche Bluetooth-Schlüssel enthalten und dürfen nicht öffentlich hochgeladen werden.

## Status der aktuellen Version

Version **3.6.10**. Alle 17 Konfigurationen bestehen `esphome config`; ob sie vollständig kompilieren, zeigt der GitHub-Workflow „Firmware-Build“. Ein umfassender Test aller Geräteauswahlen auf Hardware steht noch aus. Bitte die Betriebsfähigkeit nicht ohne eigenen Test als bestätigt darstellen.


## Nach dem Hochladen die aktuellen Bilder kontrollieren

Die README verwendet bewusst neue Bilddateinamen mit `camper-control-3.6.2-` und
das neue Logo `assets/branding/camper-control-logo-2026-12-04.png`.
Kontrolliere auf der GitHub-Seite, dass diese neuen Dateien unter `assets/` vorhanden sind.
Die alten Dateien dürfen im Repository liegen bleiben, werden aber von der README nicht mehr benutzt.
Falls noch alte Bilder angezeigt werden, `Strg + Umschalt + R` drücken.
