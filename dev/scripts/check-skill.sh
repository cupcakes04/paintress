#!/usr/bin/env bash
# Guard the shipped folders: everything in skills/<name>/ is copied into every install.
# On Windows, run it from Git Bash.
set -euo pipefail
skills="$(cd "$(dirname "$0")/../.." && pwd)/skills"
for root in "$skills"/*/; do
  name=$(basename "$root")
  grep -q "^name: $name\$" "$root/SKILL.md" || { echo "FAIL: skills/$name/SKILL.md is missing or its name isn't '$name'"; exit 1; }
  bad=$(find "$root" \( -name node_modules -o -name out -o -name media -o -name '*.mp4' -o -name '*.wav' \) -print)
  size=$(du -sk "$root" | cut -f1)
  [ -z "$bad" ] || { echo "FAIL: build/media artefacts in skills/$name/:"; echo "$bad"; exit 1; }
  [ "$size" -lt 2048 ] || { echo "FAIL: skills/$name/ is ${size} KB (limit 2048 KB)"; exit 1; }
  echo "ok: skills/$name/ is ${size} KB, no artefacts"
done
