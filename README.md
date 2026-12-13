# Cloud Studio Resources

## Aktuell: Cloud Studio Portable 3.2.1

[Android 3.2.1: Originalskripte, Build-Konfiguration und Anleitung](android/3.2.1/README.md).

Die getestete Android-Baseline umfasst Java 21, API 36, Build Tools 36.0.0, Gradle 9.6.0 und AGP 9.4.0. Der lokale Offline-Test ist in [TEST_REPORT.md](android/3.2.1/TEST_REPORT.md) dokumentiert. Der unabhängige [GitHub-Actions-Test](../../actions/workflows/android-321-smoke.yml) verwendet offizielle Quellen, baut zuerst online und danach offline. Sein tatsächlicher Status ist separat zu prüfen.

## Ressourcenrelease 1.0 (Bestand)

Die sechs eigenständigen ZIPs sind keine zusammenzufügenden ZIP-Segmente. Das Manifest enthält die exakten Dateinamen, Größen und SHA-256-Werte. Die vollständige Soundbibliothek besteht aus 13 inneren ZIPs. Die alten Release-Dateien sind unverändert; gemischte Archive mit SDK-Komponenten oder alten persönlichen Metadaten sind nicht für öffentliche Downloads freigegeben. Keine automatische Weiterverteilung solcher Dateien. Verwende offizielle Upstream-Quellen oder eigene autorisierte lokale Sicherungen.

```sh
python3 restore.py --list
python3 restore.py --archives ./release-zips --verify-only
python3 restore.py --archives ./release-zips --out ./resources --only DATEINAME
```

Der Download-Schalter erfordert eine explizite Auswahl und funktioniert ausschließlich für im Manifest freigegebene Transportarchive per HTTPS, ohne GitHub-Anmeldung. Netzwerkzugriff und tatsächlich verfügbare Dateien müssen unabhängig geprüft werden. Keine privaten Schlüssel, Tokens, fremden Library-Zugriffe oder fehlende Berechtigungen voraussetzen.

Für alle anderen Studios gelten weiterhin die Original-Skills im installierten Cloud-Studio-Portable-Plugin und deren dokumentierte Anforderungen. Ein Ressourcenarchiv stellt keine Cloud-Werkzeuge, Geräte, Subagenten oder Berechtigungen bereit. Die älteren Hinweise sind in der Git-Historie erhalten. ChatGPT-Free-Kompatibilität ist nicht verifiziert.
