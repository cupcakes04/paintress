#!/usr/bin/env bash
# Launch mcp-for-blender from WSL when Blender runs on Windows.
# The server passes temp file paths (screenshots, renders) to Blender. Windows resolves
# "/tmp/bmcp/x.png" as C:\tmp\bmcp\x.png, so make WSL's /tmp/bmcp the same directory.
set -euo pipefail
WIN_TMP=/mnt/c/tmp/bmcp
mkdir -p "$WIN_TMP"
[ -L /tmp/bmcp ] || { rm -rf /tmp/bmcp; ln -s "$WIN_TMP" /tmp/bmcp; }
export TMPDIR=/tmp/bmcp
export DISABLE_TELEMETRY=true
exec uvx mcp-for-blender@2.5.0 "$@"
