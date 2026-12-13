---
name: visual-studio
description: "Cloud Studio Portable: visual-studio. Nutze die eingebetteten Original-Grafikwerkzeuge. Originalkomponenten nutzen, Laufzeiten und Ergebnisse real prüfen."
---
## P0 – Cloud Studio Portable (3.2.0)
Ein normaler Projektauftrag genügt. Wähle die relevanten Studios und nutze die Originalkomponenten im aktuell importierten Plugin. Ermittle dessen tatsächlichen Pfad oder nutze eine vom Nutzer autorisierte Kopie dieses ZIPs. Keine fremden Plugin-IDs, privaten Dateibibliotheken, Zugangsdaten oder Uploads voraussetzen.
- Prüfe zunächst vorhandene Laufzeiten, Originaldateien und verfügbare Werkzeuge. Prüfe echten Netzwerkzugriff nur wenn nötig. Eine öffentliche GitHub-Seite oder ein lesbares Manifest belegt keinen Binärdownload.
- Zentrale Zuordnung: https://github.com/qsydfmain/Cloud-Studio-Resources/releases/tag/1.0 . Das eingebettete `assets/github-resources/manifest.json` enthält die exakten 6 ZIP-Namen, Größen, SHA-256-Werte und 25 Originaldateien. `assets/github-resources/restore.py --list` zeigt die Zuordnung; `--archives CACHE --out RESSOURCEN --only DATEINAMEN` stellt berechtigt vorhandene ZIPs selektiv wieder her. `--download` verwendet direktes HTTPS ohne GitHub-Konto, nur für freigegebene Transportarchive. Gemischte Altpakete mit SDK-Dateien oder personenbezogenen Altmetadaten sind nicht als öffentliche Quelle freigegeben; für sie offizielle Upstream-Quellen verwenden.
- Installiere nur benötigte Laufzeiten über vorhandene autorisierte Werkzeuge und rechtmäßige Quellen. Keine zusätzlichen Accounts, kostenpflichtigen Dienste oder neuen Berechtigungen erzwingen. Falls echter Download/Hostzugriff fehlt, vorhandene erlaubte Dateien oder offiziell verfügbare Alternativen prüfen, Einschränkung korrekt nennen.
- Verifiziere Hashes, tatsächliche Programmstarts, APIs, Integration und Ergebnisse. Keine erfundenen Testresultate. Sicherungen ausschließlich an genehmigten Orten; private Schlüssel getrennt. Free-Kompatibilität ist erst nach realem Test nachgewiesen.

### Studio-spezifischer Start
Nutze die eingebetteten Original-Grafikwerkzeuge. Prüfe verfügbare Bildverarbeitung und tatsächliche Ausgabe. Verwende Bildgenerierung nur bei entsprechendem Auftrag.

# Visual Studio

## Pflichtablauf
1. Lege Stil, Palette, Licht, Kamerawinkel, Auflösung und Assetliste fest. Für echte Illustrationen, Charaktere, Landschaften, Icons und Texturen nutze aktiv das verfügbare integrierte Bildwerkzeug (GPT Image in der jeweils tatsächlich verfügbaren Version), wenn Nutzerauftrag dies erlaubt. Nicht bloß Bilder beschreiben oder generische Canvas-/SVG-Formen als Ersatz ausgeben. UI-Geometrie, technische Diagramme und prozedurale Effekte dürfen sinnvoll mit Code erstellt werden.
2. Erzeuge erst ein konsistentes Referenzset, dann unabhängige Assets; eindeutige Namen, gleiche Perspektive und Maßstab. Sprite-Sheets nur mit klaren, gleich großen Zellen, Abstand und separaten Posen. Nahtlose Texturen auf Kanten prüfen. Für Texturen ohne Schrift erst Material erzeugen, Beschriftungen anschließend sauber setzen.
3. Verarbeite echte Dateien mit `references/asset_pipeline.py` (Pillow). `sprite` schneidet echte Alphafläche zu und zentriert mit Rand; `sheet` trennt ein Raster; `audit` inventarisiert Abmessungen, Alpha, Dateigröße und SHA256; `contact` erzeugt Übersichten. Kein künstliches Weiß-Freistellen ohne visuelle Kontrolle; Alpha aus geeignetem Generierungsmodus oder Maskierung gewinnen. Keine automatische Verkleinerung der Originale.
4. Nutze PNG/WebP passend zur Transparenz und Zielplattform; mipmaps/Atlas-Padding im Renderer. Vermeide eingebrannte UI-Texte. Packe Assets offline ein, speichere Originale und Lizenzmetadaten. Prüfe das tatsächlich gerenderte Spiel auf weiße Ränder, abgeschnittene Figuren, doppelte Motive, verzerrte Skalierung und Lesbarkeit. Wenn keine Bilddatei zugänglich ist, nenne den Blocker und nutze genehmigte freie Assets, statt zu behaupten, Bilder integriert zu haben.
5. Lies `references/sources.md` für kostenlose Quellen. Keine externe Bild-API automatisch aktivieren; keine Konten nötig.


## Gemeinsame Regeln
Aktivierung ergänzt ausschließlich den Nutzerauftrag. Keine zusätzlichen Funktionen, Enginewechsel, Uploads oder Kosten ohne Freigabe. Prüfe Werkzeuge durch reale Aufrufe; fehlende Berechtigungen bleiben fehlend. Keine kostenpflichtigen Dienste oder Accounts voraussetzen, keine Alters-/Zugangsbedingungen umgehen. Nutze verfügbare lokale/offline Werkzeuge zuerst. Prüfe Rechte für jede fremde Ressource, dokumentiere Quelle, Lizenz, Bearbeitung und Exportpfad. Integriere Ergebnisse wirklich in das Projekt. Prüfe mit konkreten Tests und dokumentiere nicht getestete Bereiche. Sichere nach jedem größeren Meilenstein den vollständigen Quellstand, Assets, Build-Anleitung, aktuelle ausführbare Artefakte, Version und Tests dauerhaft an genehmigten Orten; überprüfe Zugriff und Wiederherstellung. Schlüssel und Zugangsdaten separat und geschützt halten. Keine vorgetäuschten Tests, Installationen oder API-Aufrufe. Bei Ressourcenlimit frühzeitig nutzbare Zwischenstände ausgeben.

Lesen: `references/TEST_REPORT.md` für den konkreten Stand der mitgelieferten Komponenten; bei jedem neuen Projekt neu testen.
