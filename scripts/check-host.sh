#!/usr/bin/env bash
set -euo pipefail
missing=0
for tool in git python3 sha256sum; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '[OK] %s: %s\\n' "$tool" "$(command -v "$tool")"
  else
    printf '[MISSING] %s\\n' "$tool"
    missing=1
  fi
done
python3 - <<'PY'
import platform, sys
print(f"[INFO] Python: {sys.version.split()[0]}")
print(f"[INFO] Host: {platform.platform()}")
print(f"[INFO] Machine: {platform.machine()}")
PY
if [[ "$missing" -ne 0 ]]; then
  echo "Install missing host tools, then rerun."
  exit 1
fi
echo "Host baseline check passed; target compatibility is not tested."
