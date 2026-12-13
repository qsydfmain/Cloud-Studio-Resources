#!/usr/bin/env python3
"""Verify and restore the original Cloud Studio 1.0 release resources."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tempfile
import zipfile


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_package(path, package):
    if path.stat().st_size != package["size"] or digest(path) != package["sha256"]:
        raise ValueError(f"Package size/SHA-256 mismatch: {path.name}")


def download_package(manifest, package, directory):
    # The old mixed release is retained as a backup map. Never distribute SDK
    # archives or personal plugin metadata without the corresponding rights.
    if not package.get("public_download_allowed", False):
        raise RuntimeError("Mixed backup package is not cleared for public download. Use official upstream or authorized local backup.")
    import urllib.request
    url = package["url"]
    expected_url = "https://github.com/" + manifest["repository"] + "/releases/download/" + manifest["tag"] + "/" + package["name"]
    if url != expected_url:
        raise ValueError("Unexpected release URL")
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        path = Path(tmp) / package["name"]
        request = urllib.request.Request(url, headers={"User-Agent": "Cloud-Studio/3.2"})
        total = 0
        with urllib.request.urlopen(request, timeout=30) as response, path.open("wb") as out:
            if not response.url.startswith("https://"):
                raise ValueError("Non-HTTPS redirect")
            for chunk in iter(lambda: response.read(1024 * 1024), b""):
                total += len(chunk)
                if total > package["size"]:
                    raise ValueError("Package exceeds pinned size")
                out.write(chunk)
        verify_package(path, package)
        os.replace(path, directory / package["name"])


def restore(args):
    manifest = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))
    packages = manifest["packages"]
    mapping = {}
    for package in packages:
        for name in package["files"]:
            if name in mapping or not re.fullmatch(r"[A-Za-z0-9._-]+", name) or name in (".", ".."):
                raise ValueError(f"Unsafe or duplicate manifest filename: {name}")
            mapping[name] = package["name"]
    if args.list:
        for name, package in sorted(mapping.items()):
            print(f"{name}: {package}")
        return
    if args.download and not args.only:
        raise ValueError("Select exact resources with --only for network downloads")
    selected = set(args.only or mapping)
    if selected - mapping.keys():
        raise ValueError("Unknown resources: " + ", ".join(sorted(selected - mapping.keys())))
    directory = Path(args.archives).resolve()
    directory.mkdir(parents=True, exist_ok=True)
    out = Path(args.out).resolve()
    if not args.verify_only:
        out.mkdir(parents=True, exist_ok=True)
    count = 0
    for package in packages:
        wanted = sorted(selected & package["files"].keys())
        if not wanted:
            continue
        path = directory / package["name"]
        if not path.exists():
            if not args.download:
                raise FileNotFoundError(f"Missing package: {path}. Provide it or use --download for a cleared public package.")
            download_package(manifest, package, directory)
        verify_package(path, package)
        with zipfile.ZipFile(path) as z:
            infos = z.infolist()
            names = [i.filename for i in infos]
            expected = set(package["files"]) | {"SHA256SUMS.txt"}
            if len(names) != len(set(names)) or set(names) != expected:
                raise ValueError(f"Unexpected ZIP entries: {path.name}")
            if any(i.is_dir() or stat.S_ISLNK(i.external_attr >> 16) for i in infos):
                raise ValueError(f"Unexpected entry type: {path.name}")
            for name in wanted:
                sha = package["files"][name]
                target = out / name
                if not args.verify_only and target.exists():
                    if target.is_symlink() or digest(target) != sha:
                        raise ValueError(f"Existing output differs; choose another output directory: {target}")
                    print(f"ALREADY VERIFIED {name}")
                    count += 1
                    continue
                h = hashlib.sha256()
                temp = None
                try:
                    if not args.verify_only:
                        temp = tempfile.NamedTemporaryFile(dir=out, delete=False)
                    with z.open(name) as src:
                        for chunk in iter(lambda: src.read(1024 * 1024), b""):
                            h.update(chunk)
                            if temp:
                                temp.write(chunk)
                    if temp:
                        temp.close()
                    if h.hexdigest() != sha:
                        raise ValueError(f"Resource SHA-256 mismatch: {name}")
                    if temp:
                        os.replace(temp.name, target)
                    print(f"VERIFIED {name}")
                    count += 1
                finally:
                    if temp:
                        temp.close()
                        Path(temp.name).unlink(missing_ok=True)
    print(f"OK: {count}/{len(selected)} original resources verified"
          + ("" if args.verify_only else f" and restored to {out}"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", default=".", help="Directory holding the six release ZIPs")
    parser.add_argument("--out", default="restored-resources", help="Output directory")
    parser.add_argument("--only", nargs="+", help="Exact resource filenames to restore")
    parser.add_argument("--download", action="store_true", help="Fetch only public-download-cleared packages via HTTPS")
    parser.add_argument("--verify-only", action="store_true", help="Verify without extracting")
    parser.add_argument("--list", action="store_true", help="Show the resource-to-package mapping")
    try:
        restore(parser.parse_args())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"ERROR: {exc}\n")
