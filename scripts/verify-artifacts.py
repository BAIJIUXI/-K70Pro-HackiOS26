#!/usr/bin/env python3
# Verify SHA-256 checksums listed in a manifest.
# Usage: python3 scripts/verify-artifacts.py artifacts/checksums.sha256
from __future__ import annotations
import hashlib
import pathlib
import sys

def digest(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: verify-artifacts.py <checksum-manifest>")
        return 2
    manifest = pathlib.Path(sys.argv[1])
    if not manifest.is_file():
        print(f"Manifest not found: {manifest}")
        return 2
    failed = False
    for n, raw in enumerate(manifest.read_text().splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            expected, name = line.split(maxsplit=1)
            name = name.lstrip("*").strip()
        except ValueError:
            print(f"[ERROR] malformed line {n}")
            failed = True
            continue
        path = manifest.parent / name
        if not path.is_file():
            print(f"[MISSING] {path}")
            failed = True
        elif digest(path).lower() == expected.lower():
            print(f"[OK] {path}")
        else:
            print(f"[FAIL] {path}: checksum mismatch")
            failed = True
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
