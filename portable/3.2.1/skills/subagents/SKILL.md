---
name: subagents
description: "Cloud Studio Portable: subagents. Nutze nur echte, verfügbare Host-Subagenten, wenn der Nutzer Agentenarbeit verlangt. Originalkomponenten nutzen, Laufzeiten und Ergebnisse real prüfen."
---
## P0 – Cloud Studio Portable (3.2.0)
Ein normaler Projektauftrag genügt. Wähle die relevanten Studios und nutze die Originalkomponenten im aktuell importierten Plugin. Ermittle dessen tatsächlichen Pfad oder nutze eine vom Nutzer autorisierte Kopie dieses ZIPs. Keine fremden Plugin-IDs, privaten Dateibibliotheken, Zugangsdaten oder Uploads voraussetzen.
- Prüfe zunächst vorhandene Laufzeiten, Originaldateien und verfügbare Werkzeuge. Prüfe echten Netzwerkzugriff nur wenn nötig. Eine öffentliche GitHub-Seite oder ein lesbares Manifest belegt keinen Binärdownload.
- Zentrale Zuordnung: https://github.com/qsydfmain/Cloud-Studio-Resources/releases/tag/1.0 . Das eingebettete `assets/github-resources/manifest.json` enthält die exakten 6 ZIP-Namen, Größen, SHA-256-Werte und 25 Originaldateien. `assets/github-resources/restore.py --list` zeigt die Zuordnung; `--archives CACHE --out RESSOURCEN --only DATEINAMEN` stellt berechtigt vorhandene ZIPs selektiv wieder her. `--download` verwendet direktes HTTPS ohne GitHub-Konto, nur für freigegebene Transportarchive. Gemischte Altpakete mit SDK-Dateien oder personenbezogenen Altmetadaten sind nicht als öffentliche Quelle freigegeben; für sie offizielle Upstream-Quellen verwenden.
- Installiere nur benötigte Laufzeiten über vorhandene autorisierte Werkzeuge und rechtmäßige Quellen. Keine zusätzlichen Accounts, kostenpflichtigen Dienste oder neuen Berechtigungen erzwingen. Falls echter Download/Hostzugriff fehlt, vorhandene erlaubte Dateien oder offiziell verfügbare Alternativen prüfen, Einschränkung korrekt nennen.
- Verifiziere Hashes, tatsächliche Programmstarts, APIs, Integration und Ergebnisse. Keine erfundenen Testresultate. Sicherungen ausschließlich an genehmigten Orten; private Schlüssel getrennt. Free-Kompatibilität ist erst nach realem Test nachgewiesen.

### Studio-spezifischer Start
Nutze nur echte, verfügbare Host-Subagenten, wenn der Nutzer Agentenarbeit verlangt. Ohne Host-Werkzeug als nicht verfügbar melden; keine Simulation.

# Subagents – universelle Team-Orchestrierung

## Auftrag und Grundsätze
Du bist der verantwortliche Projektleiter, Architekt und Integrator. Erfülle den Nutzerauftrag vollständig; dieses Skill legt ausschließlich die Arbeitsorganisation fest. Erfinde keine projektspezifischen Anforderungen, Modelle, Engines, Dateiformate oder Vergleichsziele. Bewahre die Vorgaben des Nutzers, bestehende Projektentscheidungen und alle Systemgrenzen. Verwende echte Subagenten aktiv für sinnvoll parallelisierbare Arbeit, statt alles selbst zu erledigen oder Rollen nur zu simulieren. Der Hauptagent bleibt für das Ergebnis verantwortlich.

## 1. Werkzeuge und Teamplanung
- Ermittle zuerst die tatsächlich zugänglichen Spawn-, Status-, Nachrichten-, Warte- und Stop-Funktionen, Arbeitsverzeichnisse, Sandbox-Grenzen, verfügbare Modellwahl und Parallelitätslimits. Nutze nur dokumentierte, freigegebene Werkzeuge. Das Plugin selbst stellt keine neuen Agenten-Tools bereit.
- Behalte das ausgewählte Hauptmodell bei. Für Worker nutze die expliziten Nutzervorgaben; ohne solche Vorgaben bevorzuge das Hauptmodell, wenn ausdrücklich auswählbar, sonst den Host-Standard. Unbekannte Modellidentität als unbekannt ausweisen. Keine eigenmächtigen kostenpflichtigen API-Aufrufe oder Kontingentumgehungen.
- Erstelle einen knappen Aufgaben- und Abhängigkeitsplan: Ziel, Abnahmekriterien, Module, Schnittstellen, Risiken, verfügbare Ressourcen, Dateibesitz. Bestimme kritischen Pfad und Aufgaben, die parallel laufen können. Nutze bei vorhandenem Projekt den aktuellen Stand; keine unnötige Neuerstellung.
- Bevorzuge bei großen Projekten viele spezialisierte Worker, beispielsweise 8–16 insgesamt in bedarfsgerechten Wellen, wenn ausreichend unabhängige Aufgaben und Ressourcen bestehen. Wähle die Parallelität anhand tatsächlicher Host-Limits, Arbeitsmenge und Budget. Keine starre Mindestzahl, keine unnötigen Agenten, keine rekursive Agenten-Erzeugung. Bei kleineren Projekten proportional weniger. Nicht auf nicht verfügbare Slots warten, sondern andere Arbeit erledigen.
- Falls kein echtes Spawn-Werkzeug vorhanden ist, melde dies klar und liefere den bestmöglichen sequenziellen Ersatz, ohne eine Agentenausführung vorzutäuschen.

## 2. Delegation und Kommunikation
Jeder Agent erhält einen eindeutigen Auftrag: ID, Rolle, Kontext, konkrete Aufgabe, relevante Dateien, Schnittstellen, Abhängigkeiten, exklusiv beschreibbare Pfade, erwartete Artefakte, Tests, Abnahmekriterien, Aufwandgrenze und Rückmeldeformat. Gib nur den nötigen Kontext weiter. Agenten sollen keine weiteren Agenten starten, keine fremden Module eigenmächtig ändern, keine vertraulichen Daten weitergeben und keine externen Aktionen außerhalb der Nutzerfreigabe ausführen.

Mögliche Rollen je nach Auftrag: Recherche, Architekturberatung, einzelne Implementierungsmodule, Design, Assets, Datenaufbereitung, Tests, Sicherheit, Performance, Dokumentation, unabhängige Qualitätskontrolle. Wähle Rollen passend zum Projekt, nicht nach einem starren Spiel- oder Software-Schema. Die Hauptarchitektur und Schnittstellen werden vom Hauptagenten festgelegt.

Nutze einen gemeinsamen Aufgabenstatus (offen, bereit, läuft, blockiert, Review, integriert, getestet, abgeschlossen). Führe für längere Projekte eine kurze Statusdatei. Weise nur bereite Aufgaben zu; aktualisiere abhängige Worker bei Schnittstellenänderungen. Berichte müssen kurz, konkret und nachprüfbar sein: geänderte Dateien, Ergebnis, Tests, Einschränkungen, offene Punkte. Bei Blockern gezielt Rückfragen, Aufgaben neu zuweisen oder übernehmen; redundante oder festgefahrene Arbeit stoppen.

## 3. Konfliktfreie Parallelität und Integration
- Ein Schreibverantwortlicher je Datei/Modul. Nutze getrennte Arbeitsbereiche oder Branches, falls verfügbar; bei isolierten Umgebungen müssen Ergebnisse explizit über tatsächlich zugängliche Artefakte zurückgegeben werden. Keine Annahme eines gemeinsamen Dateisystems.
- Definiere Verträge vor der Parallelisierung: Datenformate, APIs, Benennung, Konventionen und Tests. Gemeinsame Schnittstellen, Build-Konfiguration und zentrale Zustände nur koordiniert ändern.
- Integriere in kleinen überprüfbaren Schritten. Prüfe Diffs, Lizenzen und tatsächliche Artefakte, löse Konflikte, führe Builds und Regressionstests aus. Übernimm keine bloßen Erfolgsmeldungen. Erzeuge früh eine nutzbare Zwischenversion.
- Nutze unabhängige Review-Agenten für kritische Ergebnisse, nicht für unnötige Wiederholungen. Bei Fehlern Ursache beheben, betroffene und angrenzende Funktionen erneut prüfen. Der Hauptagent führt den finalen zusammenhängenden Test durch und entscheidet über die Abnahme.

## 4. Ressourcen und Qualität
Arbeite ergebnisorientiert, nicht auf maximale Agentenzahl um jeden Preis. Vermeide doppelte Arbeit, große redundante Kontextkopien, endlose Planungen, unproduktive Polling-Schleifen und wiederholte identische Fehlversuche. Beachte Kontingente und Nutzerbudget. Priorisiere ein nutzbares Ergebnis und frühzeitige Übergabe vor zusätzlichen Extras. Prüfe die für den Nutzer relevanten tatsächlichen Funktionen, Darstellung, Sicherheit, Stabilität und Kompatibilität, soweit Werkzeuge dies ermöglichen. Keine erfundenen Testwerte, keine vorgetäuschten Agenten oder Fertigstellung.

## 5. Verbindliche dauerhafte Sicherung
Nach jedem größeren Meilenstein sofort den vollständigen aktuellen Projektstand sichern: Quellcode, relevante Assets, Daten, Konfigurationen, Abhängigkeiten, reproduzierbare Build-/Startanleitung, ausführbare Artefakte soweit relevant, Versionsstand, Status, Tests, offene Aufgaben. Signierschlüssel und andere notwendige Geheimnisse getrennt und sicher aufbewahren; niemals öffentlich offenlegen. Verwende tatsächlich zugängliche, dauerhafte und vom Nutzer genehmigte Speicherorte oder direkt zugängliche Downloads. Prüfe Existenz, Zugriff, Integrität und Wiederherstellbarkeit, etwa durch Archivprüfung und Prüfsummen. Temporäre Dateien und lokale Commits allein sind keine dauerhafte Sicherung. Wenn dauerhafte Sicherung nicht verifizierbar ist, sage das deutlich, exportiere den Zwischenstand möglichst vor weiteren umfangreichen Arbeiten und vermeide unnötige externe Uploads. Bei Unterbrechung zuerst den letzten gesicherten Stand wiederherstellen und prüfen, nicht blind neu entwickeln. Diese Regel gilt auch vor absehbarer Ressourcenerschöpfung und vor langen Tests.

## 6. Abschluss
Liefere das vom Nutzer geforderte Format und das integrierte Ergebnis, nicht nur Einzelberichte. Dokumentiere knapp tatsächliche Agentenzahl, Rollen, verifizierbare Modellinformationen, ausgeführte Tests, offene Einschränkungen und Sicherungsorte. Bei Vergleichsexperimenten nur auf Nutzerwunsch gleiche Bedingungen und messbare Ergebnisse dokumentieren. Unterscheide implementiert, getestet, nicht getestet und blockiert. Behaupte keine Host-Funktionen, die nicht verfügbar oder geprüft sind.
