#!/usr/bin/env bash
set -euo pipefail
api=${1:-35}; tools=${2:-35.0.0}; shift $(( $# > 1 ? 2 : $# ))
[[ "$api" =~ ^[0-9]+$ && "$tools" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo 'Invalid SDK version' >&2; exit 64; }
sdk=${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}
if [[ -z "$sdk" ]]; then
  for candidate in /usr/local/lib/android/sdk /opt/android-sdk "$HOME/Android/Sdk" "${XDG_CACHE_HOME:-$HOME/.cache}/cloud-workbench/android-sdk"; do
    if [[ -d "$candidate" ]]; then sdk=$candidate; break; fi
  done
fi
sdk=${sdk:-${XDG_CACHE_HOME:-$HOME/.cache}/cloud-workbench/android-sdk}
sdk=$(realpath -m "$sdk")
manager=$(command -v sdkmanager || true)
if [[ -z "$manager" ]]; then
  for candidate in "$sdk"/cmdline-tools/latest/bin/sdkmanager "$sdk"/cmdline-tools/*/bin/sdkmanager "$sdk"/tools/bin/sdkmanager; do
    if [[ -x "$candidate" ]]; then manager=$candidate; break; fi
  done
fi
ready() {
  [[ -f "$sdk/platforms/android-$api/android.jar" && -x "$sdk/platform-tools/adb" ]] || return 1
  local b; for b in aapt2 apksigner zipalign; do [[ -x "$sdk/build-tools/$tools/$b" ]] || return 1; done
}
bootstrap_manager() {
  local tmp archive expected url
  expected=4e4c464f145a7512b57d088ac6c278c03c9eea610886b35a5e0804e74eedf583
  url=https://dl.google.com/android/repository/commandlinetools-linux-15859902_latest.zip
  [[ $(uname -s) == Linux ]] || { echo 'SDK bootstrap requires Linux' >&2; return 69; }
  for cmd in java curl unzip sha256sum; do command -v "$cmd" >/dev/null || { echo "Missing bootstrap dependency: $cmd" >&2; return 69; }; done
  tmp=$(mktemp -d); CWB_BOOTSTRAP_TMP=$tmp; trap 'rm -rf -- "$CWB_BOOTSTRAP_TMP"' EXIT
  archive=${CWB_ANDROID_TOOLS_ZIP:-$tmp/tools.zip}
  if [[ -z ${CWB_ANDROID_TOOLS_ZIP:-} ]]; then
    echo 'Downloading official Android command-line tools (SHA-256 pinned)' >&2
    curl --fail --location --connect-timeout 8 --max-time 300 --retry 0 -o "$archive" "$url" || { echo 'SDK bootstrap blocked: download failed; use an authorized network-enabled runner or verified offline archive.' >&2; return 69; }
  fi
  [[ -f "$archive" ]] || { echo 'SDK bootstrap archive not found' >&2; return 66; }
  local actual; actual=$(sha256sum "$archive" | cut -d' ' -f1)
  [[ "$actual" == "$expected" ]] || { echo 'SDK bootstrap archive SHA-256 mismatch; refusing to install' >&2; return 65; }
  unzip -q "$archive" -d "$tmp/extract" || return 69
  [[ -x "$tmp/extract/cmdline-tools/bin/sdkmanager" ]] || { echo 'SDK bootstrap archive layout invalid' >&2; return 69; }
  mkdir -p "$sdk/cmdline-tools" || return 69
  [[ ! -e "$sdk/cmdline-tools/latest" ]] || { echo 'Existing SDK command-line tools directory is incomplete; choose a fresh SDK directory' >&2; return 69; }
  mv "$tmp/extract/cmdline-tools" "$sdk/cmdline-tools/latest" || return 69
  manager="$sdk/cmdline-tools/latest/bin/sdkmanager"
}
if ! ready || (( $# > 0 )); then
  if [[ -z "$manager" || ! -x "$manager" ]]; then bootstrap_manager || exit "$?"; fi
  # Do not silently accept license agreements. Runner must already have required licenses.
  "$manager" --sdk_root="$sdk" --install "platform-tools" "platforms;android-$api" "build-tools;$tools" "$@" </dev/null || { echo 'SDK component installation failed; check network, existing license acceptance and requested packages.' >&2; exit 69; }
fi
ready || { echo 'SDK installation incomplete' >&2; exit 69; }
"$sdk/platform-tools/adb" version
"$sdk/build-tools/$tools/apksigner" version
if [[ -n "${GITHUB_ENV:-}" ]]; then printf 'ANDROID_HOME=%s\nANDROID_SDK_ROOT=%s\n' "$sdk" "$sdk" >> "$GITHUB_ENV"; fi
if [[ -n "${GITHUB_PATH:-}" ]]; then printf '%s\n' "$sdk/platform-tools" "$sdk/build-tools/$tools" >> "$GITHUB_PATH"; fi
