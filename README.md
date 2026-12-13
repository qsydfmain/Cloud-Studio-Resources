# Cloud Studio Resources

## Aktuell: Cloud Studio Portable 3.2.1 – Android-Reparatur

[Android 3.2.1: Originalskripte, Build-Konfiguration und Anleitung](android/3.2.1/README.md). Die neue Baseline verwendet API 36, Build Tools 36.0.0, Java 21, Gradle 9.6.0 und AGP 9.4.0. Der frühere Release 1.0 bleibt unverändert. Keine privaten SDK-/Cache-Archive erneut veröffentlichen. Der unten dokumentierte ältere Android-Weg ist historisch.

# -Studio-Resources

## Cloud Studio – Ressourcenrelease 1.0

Die sechs ZIPs unter [Release 1.0](https://github.com/qsydfmain/Cloud-Studio-Resources/releases/tag/1.0) sind eigenständige Transportarchive, keine zusammenzufügenden ZIP-Segmente. Sie enthalten 25 Originaldateien (2.710.746.611 Bytes). Die vollständige Soundbibliothek besteht aus 13 inneren ZIPs.

### Automatischer Start für Cloud Studio

1. Lies `manifest.json` und `restore.py` aus diesem Repository. Der Manifest-Tag ist fest auf `1.0` gesetzt. Wähle nur die benötigten Originaldateien.
2. Prüfe, ob die Dateien bereits in der aktuellen Arbeitsumgebung oder einer autorisierten Bibliothek vorliegen. Verwende existierende geprüfte Dateien. Bei bereits autorisiertem GitHub CLI und verfügbarem Netzwerk kann das Skript fehlende Release-ZIPs laden. Die ChatGPT-GitHub-Anbindung kann Metadaten und Text lesen, bietet derzeit aber keinen direkten Binärdownload dieser Release-Dateien.
3. Das Skript überprüft sowohl Größe und SHA-256 jedes Transportarchivs als auch den SHA-256 jeder ausgewählten Originaldatei. Es bewahrt die ursprünglichen Dateinamen und überschreibt keine abweichenden vorhandenen Dateien. Eine fehlende oder beschädigte Datei ist ein echter Blocker.
4. Verwende anschließend die unveränderten Original-Skills und deren Installer. Prüfe Laufzeitversionen und tatsächliche Programmstarts. Keine Neuinstallation auf dem Smartphone erforderlich. Keine privaten Schlüssel, Tokens oder Zugangsdaten veröffentlichen. Keine fehlenden Berechtigungen umgehen.

### Beispiele (Python 3.11+ für die Original-Skills)

Die Beispiele werden in einer geeigneten Linux-Arbeitsumgebung ausgeführt, nicht auf dem Handy.

```sh
# Vollständige lokale Wiederherstellung aus dem Ordner mit den sechs ZIPs:
python3 restore.py --archives ./release-zips --out ./resources

# Nur die Zuordnung anzeigen:
python3 restore.py --list

# Alle Archive ohne Extraktion prüfen:
python3 restore.py --archives ./release-zips --verify-only

# Selektiver Download bei bereits autorisiertem GitHub CLI:
python3 restore.py --archives ./release-zips --out ./resources --download --only Cloud-Workbench-3.0.0.zip Cloud-Workbench-3.0.0-Start.json blender-4.bin
```

Der Download-Schalter verwendet ausschließlich eine bereits autorisierte GitHub-CLI-Verbindung. Er richtet keine Anmeldung ein. Bei fehlendem Netzwerk oder fehlender Berechtigung abbrechen und die vorhandene autorisierte Library verwenden.

### Original-Skills bereitstellen

Nach Wiederherstellung des Plugin-ZIPs und des Startmanifests:

```sh
python3 -c "import zipfile; from pathlib import Path; Path('restore-studio.py').write_bytes(zipfile.ZipFile('resources/Cloud-Workbench-3.0.0.zip').read('assets/restore-studio.py'))"
python3 restore-studio.py resources/Cloud-Workbench-3.0.0.zip 77b9c56d564f0249821e3953a96b6bb9e05a198b39aa733d7a5903bd7088d689 original-skills 3d-studio visual-studio ui-studio android-studio sound-studio mobile-compatibility performance-studio subagents
```

Der Zielordner `original-skills` muss neu sein. Die Installation der jeweiligen Laufzeit erfolgt mit den dort enthaltenen Originalskripten.

- Blender: `python3 original-skills/skills/3d-studio/references/install_blender.py resources/blender-4.bin 23432b064977908beb1ab4b7f32f024e7331105c875c187dce002aff84b10c11 blender-runtime`
- Android: `python3 original-skills/skills/android-studio/references/scripts/install-offline-toolchain.py --archives resources --dest android-runtime`. Die geprüfte Offline-Kombination nutzt Gradle 8.13, Android API 36 und Build-Tools 36.0.0. JDK und weitere projektabhängige Komponenten werden bei Bedarf separat benötigt.
- Sound: `python3 original-skills/skills/sound-studio/references/full_sound_library.py search "footstep" --limit 8`. Danach den im Katalog angegebenen exakten Soundpfad mit `get`, `--out` und `--shards resources` extrahieren. Den benötigten Shard vorher anhand des Manifests wiederherstellen.
- Die übrigen Skills verwenden ihre Originalkomponenten und tatsächliche Host-Werkzeuge. Ein Archiv kann keine fehlenden echten Subagenten, Geräte oder Cloud-Berechtigungen bereitstellen.

### Prüfstand

- Alle 6 Release-Assets vorhanden, Upload-Status erfolgreich.
- SHA-256 aller 6 GitHub-Assets stimmt exakt mit den erneut materialisierten Space-ZIPs überein.
- 25/25 Originaldateien per SHA-256 geprüft und tatsächlich lokal extrahiert.
- 8/8 Original-Skills mit 271 Dateien über das mitgelieferte Original-Restore-Skript wiederhergestellt.
- Automatischer Binärdownload aus dem privaten GitHub-Release nicht getestet: GitHub CLI war in der geprüften Laufzeit nicht vorhanden. Keine Aussage über die Funktionsfähigkeit in ChatGPT Free.
- Die Original-Skills und das Startmanifest enthalten noch die bisherige private Library-Route. Die neue GitHub-Ressourcenroute ist vorbereitet, jedoch noch nicht im installierten Plugin als Standard aktiviert.
- Das Repository vorerst privat halten. Vor Weitergabe Lizenzen und Berechtigungen der enthaltenen Drittanbieterressourcen prüfen. Keine Originaldateien aus Space löschen, bevor die GitHub-Wiederherstellung im Zielkonto tatsächlich erfolgreich war.
