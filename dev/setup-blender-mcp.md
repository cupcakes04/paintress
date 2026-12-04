# Setup: Blender + blender-mcp

What it unlocks: Claude drives Blender to **source** real 3D models (Poly Haven, Poly Pizza,
Sketchfab), **generate** them (Meshy, Tripo, Hyper3D Rodin, Hunyuan3D), model, light, render,
and export glTF for three.js. Capability summary: `vendor/INDEX.md`.

Machine this was written on: Windows + WSL2 (Ubuntu), Claude Code running in WSL,
Blender 5.3 on Windows, mcp-for-blender **2.5.0**. Done 2026-12-04.

## How the pieces connect

```
Claude Code (WSL) ──stdio──▶ MCP server: uvx mcp-for-blender (WSL)
                                   │ TCP localhost:9876
                                   ▼
                           Blender add-on socket server (Windows)
```

WSL must be in **mirrored networking** so WSL's `localhost` is Windows' `localhost`.
Check: `wslinfo --networking-mode`. If it says `mirrored` (it did on this machine), skip
the rest of this paragraph; no restart is needed. Only if it says `nat`, add to
`C:\Users\<you>\.wslconfig`:

```ini
[wsl2]
networkingMode=mirrored
```

then `wsl --shutdown` from Windows (this ends every WSL session, including Claude Code).
Don't use the add-on's "Allow Remote Connections" instead: the socket has no
authentication and runs arbitrary Python.

## Steps

Done by Claude (from WSL):

1. **uv** in WSL: already at `~/.local/bin/uv`. (Else: `curl -LsSf https://astral.sh/uv/install.sh | sh`.)
2. **Add-on into Blender's user add-ons folder**, matching the server version:
   ```bash
   ADDONS="/mnt/c/Users/<you>/AppData/Roaming/Blender Foundation/Blender/5.3/scripts/addons"
   mkdir -p "$ADDONS"
   BLENDERMCP_ADDONS_DIR="$ADDONS" DISABLE_TELEMETRY=true uvx mcp-for-blender@2.5.0 install-addon
   ```
3. **Register the MCP server** with Claude Code through the wrapper (local scope, pinned,
   telemetry off):
   ```bash
   claude mcp add blender --scope local -- /path/to/paintress/dev/scripts/blender-mcp.sh
   ```
   Why a wrapper: the server hands Blender temp paths like `/tmp/blender_look_<pid>.png`.
   Blender on Windows resolves that as `C:\tmp\...`, so the server (in WSL) never finds the
   file and `look` fails. The wrapper sets `TMPDIR=/tmp/bmcp` and symlinks it to
   `/mnt/c/tmp/bmcp`, which is the same directory Windows resolves `/tmp/bmcp` to.
   (In the VS Code extension, the CLI is at
   `~/.vscode-server/extensions/anthropic.claude-code-<ver>/resources/native-binary/claude`.)

Done by you, in Blender:

4. **Restart Blender, then enable the add-on**: Edit → Preferences → Add-ons → search
   "MCP for Blender" → tick **Interface: MCP for Blender**.
   If you get *"Add-on not loaded: blender_mcp, cause: No module named 'blender_mcp'"*: the
   `scripts/addons` folder was created while Blender was running, and Blender only adds it
   to its import path at startup. Fully quit and reopen Blender. If it persists: Add-ons →
   ⌄ menu (top right) → **Install from Disk…** → pick `blender_mcp.py` from that folder.
5. **Start it**: in the 3D viewport press `N` → **MCP for Blender** tab → tick
   **Poly Haven** (CC0, no key) → **Start MCP Server**. Leave Bind Address on `localhost`.
6. *(Optional, recommended)* **Poly Pizza** (~10k low-poly models, good for stylised
   vehicles and people): free key at poly.pizza/settings/api → tick **Use assets from
   Poly Pizza** → paste the key. Keys are stored in Blender's preferences, never in this repo.
7. **Restart Claude Code** (VS Code: reload window, new session) so the `blender` tools load.
   Session state lives in this repo, so nothing is lost.

## Check it works

From WSL, with Blender open and the server started:

```bash
nc -z localhost 9876 && echo "Blender socket reachable"
```

In a new Claude Code session, the `blender` tools should be listed; ask for
"scene info" as a first call.

## Exporting into the repo

Blender (Windows) can write straight into the WSL filesystem:
`\\wsl.localhost\Ubuntu\home\<you>\projects\paintress\canvas\<job>\assets\...`
Export glTF binary (`.glb`) for three.js.

## Safety and licences

- The `execute_blender_code` tool runs arbitrary Python inside Blender. Save your
  Blender work first. `BLENDER_MCP_SAFE_MODE=1` (add with `-e` in step 3) validates scripts
  and blocks file/network/process access while still allowing modelling, import and export.
- Telemetry: off via `DISABLE_TELEMETRY=true`. Content telemetry is opt-in in the add-on
  preferences; leave it unticked.
- Poly Haven: CC0. Poly Pizza: ~69% CC-BY, so record the credit (the add-on writes
  `polypizza_attribution` onto imported objects). Copy credits into the job's `notes.md`.
- Sketchfab: per-model licences; check before any public use.

## Updating

```bash
uvx mcp-for-blender@latest update   # then re-pin the version in step 3 and this file
```
