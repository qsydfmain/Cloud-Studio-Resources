---
name: performance-studio
description: "Cloud Studio Portable: performance-studio. Nutze eingebettete Messwerkzeuge für reale Framezeiten. Originalkomponenten nutzen, Laufzeiten und Ergebnisse real prüfen."
---
## P0 – Cloud Studio Portable (3.2.0)
Ein normaler Projektauftrag genügt. Wähle die relevanten Studios und nutze die Originalkomponenten im aktuell importierten Plugin. Ermittle dessen tatsächlichen Pfad oder nutze eine vom Nutzer autorisierte Kopie dieses ZIPs. Keine fremden Plugin-IDs, privaten Dateibibliotheken, Zugangsdaten oder Uploads voraussetzen.
- Prüfe zunächst vorhandene Laufzeiten, Originaldateien und verfügbare Werkzeuge. Prüfe echten Netzwerkzugriff nur wenn nötig. Eine öffentliche GitHub-Seite oder ein lesbares Manifest belegt keinen Binärdownload.
- Zentrale Zuordnung: https://github.com/qsydfmain/Cloud-Studio-Resources/releases/tag/1.0 . Das eingebettete `assets/github-resources/manifest.json` enthält die exakten 6 ZIP-Namen, Größen, SHA-256-Werte und 25 Originaldateien. `assets/github-resources/restore.py --list` zeigt die Zuordnung; `--archives CACHE --out RESSOURCEN --only DATEINAMEN` stellt berechtigt vorhandene ZIPs selektiv wieder her. `--download` verwendet direktes HTTPS ohne GitHub-Konto, nur für freigegebene Transportarchive. Gemischte Altpakete mit SDK-Dateien oder personenbezogenen Altmetadaten sind nicht als öffentliche Quelle freigegeben; für sie offizielle Upstream-Quellen verwenden.
- Installiere nur benötigte Laufzeiten über vorhandene autorisierte Werkzeuge und rechtmäßige Quellen. Keine zusätzlichen Accounts, kostenpflichtigen Dienste oder neuen Berechtigungen erzwingen. Falls echter Download/Hostzugriff fehlt, vorhandene erlaubte Dateien oder offiziell verfügbare Alternativen prüfen, Einschränkung korrekt nennen.
- Verifiziere Hashes, tatsächliche Programmstarts, APIs, Integration und Ergebnisse. Keine erfundenen Testresultate. Sicherungen ausschließlich an genehmigten Orten; private Schlüssel getrennt. Free-Kompatibilität ist erst nach realem Test nachgewiesen.

### Studio-spezifischer Start
Nutze eingebettete Messwerkzeuge für reale Framezeiten. Ohne tatsächliches Gerät keine gemessenen Smartphone-FPS behaupten.

# Performance Studio

## Vorgehen
1. Zielplattform, reale Hardware, Auflösung, Grafikqualität, reproduzierbaren Testpfad und Budget festlegen. Bei Nothing Phone 3a nur bei tatsächlichem Zielgerät; keine Zielhardware erfinden. Ziel 60/90/120 Hz = 16,67/11,11/8,33 ms; Display-Refresh ist nicht Rendering-FPS.
2. Baseline vor Änderungen messen, Warmup und gleiche Szenen. `references/frame-meter.js` misst requestAnimationFrame-Abstände im aktiven Browser-Tab und exportiert JSON; das ist eine Scheduling-Messung, kein GPU-Profil. `references/frame_report.py` analysiert P50/P95/P99, Budgetüberschreitungen und durchschnittliche Rate. Android bei autorisiertem ADB: `references/android-profile.sh PACKAGE SERIAL OUT`, dumpsys gfxinfo/meminfo; Perfetto/FrameTimeline und GPU-Profiler einsetzen, falls verfügbar. Dokumentiere Renderer (Software vs Hardware), Testgerät, Dauer, tatsächliche FPS, Messmethode und Einschränkungen.
3. Ursachen statt Symptome beheben: CPU-Profile, GC/Allokationen, übermäßige Draw Calls, Instancing wo sinnvoll, Texture Atlas/Kompression, LOD, Culling, Batch, Cache, Shader-Warmup, Asset-Streaming, Layout-Thrashing, Eingabepipeline. Blur/Refraction nur auf relevanten Flächen und kontrolliert; Grafikqualität nicht ungefragt verschlechtern. Eingabelatenz und Frame pacing messen, nicht nur Durchschnitt. Akku/Temperatur bei echten Langtests.
4. Vergleichbare Nachmessung und Regressionstests. `python references/frame_report.py before.json --compare after.json --target 120` gibt relative Veränderungen aus. Ein synthetischer Test beweist die Auswertung, nicht Geräteperformance. Offline- und Speicherstabilität testen. Android: https://developer.android.com/topic/performance ; Perfetto https://perfetto.dev/ .


## Gemeinsame Regeln
Aktivierung ergänzt ausschließlich den Nutzerauftrag. Keine zusätzlichen Funktionen, Enginewechsel, Uploads oder Kosten ohne Freigabe. Prüfe Werkzeuge durch reale Aufrufe; fehlende Berechtigungen bleiben fehlend. Keine kostenpflichtigen Dienste oder Accounts voraussetzen, keine Alters-/Zugangsbedingungen umgehen. Nutze verfügbare lokale/offline Werkzeuge zuerst. Prüfe Rechte für jede fremde Ressource, dokumentiere Quelle, Lizenz, Bearbeitung und Exportpfad. Integriere Ergebnisse wirklich in das Projekt. Prüfe mit konkreten Tests und dokumentiere nicht getestete Bereiche. Sichere nach jedem größeren Meilenstein den vollständigen Quellstand, Assets, Build-Anleitung, aktuelle ausführbare Artefakte, Version und Tests dauerhaft an genehmigten Orten; überprüfe Zugriff und Wiederherstellung. Schlüssel und Zugangsdaten separat und geschützt halten. Keine vorgetäuschten Tests, Installationen oder API-Aufrufe. Bei Ressourcenlimit frühzeitig nutzbare Zwischenstände ausgeben.

Lesen: `references/TEST_REPORT.md` für den konkreten Stand der mitgelieferten Komponenten; bei jedem neuen Projekt neu testen.
