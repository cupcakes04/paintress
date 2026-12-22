#!/usr/bin/env bash
# Guard the shipped folder: everything in skills/paintress/ is copied into every install.
# On Windows, run it from Git Bash.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)/skills/paintress"
bad=$(find "$root" \( -name node_modules -o -name out -o -name media -o -name '*.mp4' -o -name '*.wav' \) -print)
size=$(du -sk "$root" | cut -f1)
[ -z "$bad" ] || { echo "FAIL: build/media artefacts in skills/paintress/:"; echo "$bad"; exit 1; }
[ "$size" -lt 2048 ] || { echo "FAIL: skills/paintress/ is ${size} KB (limit 2048 KB)"; exit 1; }
echo "ok: skills/paintress/ is ${size} KB, no artefacts"
