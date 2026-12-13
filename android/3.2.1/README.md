# Android build recovery – Cloud Studio Portable 3.2.1

The original 3.2.1 recovery scripts and Java phone/Wear OS smoke project are mirrored here. The prior 1.0 resource release remains unchanged.

## Fresh environment (no private library needed)

Use Linux x86_64, Java 21, the official Android SDK command-line tools (accept applicable SDK terms yourself), API 36, Build Tools 36.0.0, Gradle 9.6.0 and Android Gradle Plugin 9.4.0. Obtain Gradle from https://services.gradle.org/distributions/ and verify its official SHA-256. Install the SDK packages using sdkmanager. Run the initial build with network access to Google Maven and Maven Central. Once populated, rerun with --offline. The GitHub Actions workflow demonstrates this route on a hosted runner; it does not redistribute SDK or dependency caches.

```sh
cd android/3.2.1/smoke-project-api36-agp94
gradle --no-daemon clean :phone:assembleDebug :watch:assembleDebug
gradle --offline --no-daemon clean :phone:assembleDebug :watch:assembleDebug
```

## Verified offline archive route (own authorized archives only)

```sh
python3 android/3.2.1/scripts/restore-api36-agp94.py --sdk-backup SDK.zip --gradle-archive GRADLE.zip --cache CACHE.zip --dest NEW_DIR --smoke
```

The exact archived bytes are required; the script pins their SHA-256 hashes. Do not fetch mixed archives with redistribution restrictions from public sources, or assume another user's private library access. If the matching backup is unavailable, use official upstream components and the online-to-offline build route above. The existing project must keep its own compatible Gradle/AGP/JDK and release signing identity.

See TEST_REPORT.md for previous local test scope. A GitHub run must independently pass before claiming this public route has been tested. ADB, physical devices, other project dependencies, and ChatGPT Free remain unverified. No private keys, credentials, personal metadata or SDK/cache archives are published here.
