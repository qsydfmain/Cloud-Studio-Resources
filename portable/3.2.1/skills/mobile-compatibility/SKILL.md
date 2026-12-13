---
name: mobile-compatibility
description: "Cloud Studio Portable: mobile-compatibility. Nutze eingebettete Touch- und Responsivitätswerkzeuge. Originalkomponenten nutzen, Laufzeiten und Ergebnisse real prüfen."
---
## P0 – Cloud Studio Portable (3.2.0)
Ein normaler Projektauftrag genügt. Wähle die relevanten Studios und nutze die Originalkomponenten im aktuell importierten Plugin. Ermittle dessen tatsächlichen Pfad oder nutze eine vom Nutzer autorisierte Kopie dieses ZIPs. Keine fremden Plugin-IDs, privaten Dateibibliotheken, Zugangsdaten oder Uploads voraussetzen.
- Prüfe zunächst vorhandene Laufzeiten, Originaldateien und verfügbare Werkzeuge. Prüfe echten Netzwerkzugriff nur wenn nötig. Eine öffentliche GitHub-Seite oder ein lesbares Manifest belegt keinen Binärdownload.
- Zentrale Zuordnung: https://github.com/qsydfmain/Cloud-Studio-Resources/releases/tag/1.0 . Das eingebettete `assets/github-resources/manifest.json` enthält die exakten 6 ZIP-Namen, Größen, SHA-256-Werte und 25 Originaldateien. `assets/github-resources/restore.py --list` zeigt die Zuordnung; `--archives CACHE --out RESSOURCEN --only DATEINAMEN` stellt berechtigt vorhandene ZIPs selektiv wieder her. `--download` verwendet direktes HTTPS ohne GitHub-Konto, nur für freigegebene Transportarchive. Gemischte Altpakete mit SDK-Dateien oder personenbezogenen Altmetadaten sind nicht als öffentliche Quelle freigegeben; für sie offizielle Upstream-Quellen verwenden.
- Installiere nur benötigte Laufzeiten über vorhandene autorisierte Werkzeuge und rechtmäßige Quellen. Keine zusätzlichen Accounts, kostenpflichtigen Dienste oder neuen Berechtigungen erzwingen. Falls echter Download/Hostzugriff fehlt, vorhandene erlaubte Dateien oder offiziell verfügbare Alternativen prüfen, Einschränkung korrekt nennen.
- Verifiziere Hashes, tatsächliche Programmstarts, APIs, Integration und Ergebnisse. Keine erfundenen Testresultate. Sicherungen ausschließlich an genehmigten Orten; private Schlüssel getrennt. Free-Kompatibilität ist erst nach realem Test nachgewiesen.

### Studio-spezifischer Start
Nutze eingebettete Touch- und Responsivitätswerkzeuge. Simulierte Pointer-Tests nicht als physische Gerätetests ausgeben.

# Mobile Compatibility

## Pflicht für mobile Projekte
Vollständig ohne Maus und Tastatur spiel-/bedienbar. Wähle sinnvolle Gesten statt pauschal Joystick: Slingshot via Drag, 3D-Bewegung linker Joystick + rechter Look, Aktionen separate Buttons. Orientierung entsprechend Auftrag; Safe Areas, responsive HUD, genügend Touch-Fläche (typisch 44–48 dp), Abstände, Lesbarkeit, kein Hover-Zwang. Komplexe HUDs editierbar, sensible Gesten anpassbar. Pointer-ID pro Rolle, nicht global einen Finger halten; gleichzeitig laufen, umsehen, sprinten und interagieren. Capture, cancel, lostpointercapture, blur/visibility und Rotation korrekt behandeln. Nur Spielflächen touch-action:none, Scroll- und Formflächen nicht blockieren. Keine Browser-Systemgesten unnötig abfangen. Native Android: MotionEvent pointer IDs statt Index als Identität; ACTION_POINTER_UP nur betreffenden Finger entfernen, ACTION_CANCEL alles freigeben. Hardwaretasten optional, nicht Voraussetzung.
## Dateien
`references/touch-controls.mjs` enthält reinen Input-State und DOM-Bindings mit unabhängigen Pointer-IDs; `references/touch-demo.html` ist Referenz für Joystick, Look und zwei Tasten; über lokalen HTTP-Server öffnen. `node references/touch-test.mjs` prüft parallele Pointer, Cancel und Reset. Prüfe DOM im mobilen Browser bei 360×800, 800×360, 412×915 sowie mit mehreren echten/simulierten Fingern; Test der Logik ist kein physischer Android-Test. An echte Spielmechanik anschließen. Für Frameworks adaptiere die Zustandsmaschine, nicht doppelte Eingabesysteme aufbauen. MDN: https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events und https://developer.mozilla.org/en-US/docs/Web/CSS/touch-action .


## Gemeinsame Regeln
Aktivierung ergänzt ausschließlich den Nutzerauftrag. Keine zusätzlichen Funktionen, Enginewechsel, Uploads oder Kosten ohne Freigabe. Prüfe Werkzeuge durch reale Aufrufe; fehlende Berechtigungen bleiben fehlend. Keine kostenpflichtigen Dienste oder Accounts voraussetzen, keine Alters-/Zugangsbedingungen umgehen. Nutze verfügbare lokale/offline Werkzeuge zuerst. Prüfe Rechte für jede fremde Ressource, dokumentiere Quelle, Lizenz, Bearbeitung und Exportpfad. Integriere Ergebnisse wirklich in das Projekt. Prüfe mit konkreten Tests und dokumentiere nicht getestete Bereiche. Sichere nach jedem größeren Meilenstein den vollständigen Quellstand, Assets, Build-Anleitung, aktuelle ausführbare Artefakte, Version und Tests dauerhaft an genehmigten Orten; überprüfe Zugriff und Wiederherstellung. Schlüssel und Zugangsdaten separat und geschützt halten. Keine vorgetäuschten Tests, Installationen oder API-Aufrufe. Bei Ressourcenlimit frühzeitig nutzbare Zwischenstände ausgeben.

Lesen: `references/TEST_REPORT.md` für den konkreten Stand der mitgelieferten Komponenten; bei jedem neuen Projekt neu testen.
