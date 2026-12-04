#!/usr/bin/env bash
# Guard the shipped folder: everything in plugin/ is copied into every install.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)/plugin"
bad=$(find "$root" \( -name node_modules -o -name out -o -name media -o -name '*.mp4' -o -name '*.wav' \) -print)
size=$(du -sk "$root" | cut -f1)
[ -z "$bad" ] || { echo "FAIL: build/media artefacts in plugin/:"; echo "$bad"; exit 1; }
[ "$size" -lt 2048 ] || { echo "FAIL: plugin/ is ${size} KB (limit 2048 KB)"; exit 1; }
echo "ok: plugin/ is ${size} KB, no artefacts"
