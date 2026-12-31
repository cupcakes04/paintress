# Setup: Blender + blender-mcp

What it unlocks: the AI client drives Blender to **source** real 3D models (Poly Haven, Poly Pizza,
Sketchfab), **generate** them (Meshy, Tripo, Hyper3D Rodin, Hunyuan3D), model, light, render,
and export glTF for three.js. Capability summary: `vendor/INDEX.md`.

Machine: Windows, Blender 5.3, mcp-for-blender **2.5.0**. First set up from WSL on
2026-12-04; moved to native Windows on 2026-12-22 (decision 44).

## How the pieces connect

```
AI client (Windows) ──stdio──▶ MCP server: uvx mcp-for-blender (Windows)
                                   │ TCP localhost:9876
                                   ▼
                           Blender add-on socket server (Windows)
```

Don't turn on the add-on's "Allow Remote Connections": the socket has no authentication
and runs arbitrary Python.

## Steps

Done by Claude:

1. **uv** on Windows: `winget install --id astral-sh.uv -e --scope user`. Restart the AI
   client afterwards so it sees the new PATH.
2. **Add-on into Blender's user add-ons folder**, matching the server version (PowerShell):
   ```powershell
   $env:DISABLE_TELEMETRY = "true"; uvx mcp-for-blender@2.5.0 install-addon
   ```
3. **Register the MCP server**: `.mcp.json` in the repo root (pinned, telemetry off). Claude
   Code reads it when the folder is opened and asks for approval once. Other clients need
   the same command, args and env in their own MCP config.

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
7. **Restart the AI client** and open this folder, so the `blender` tools load.
   Session state lives in this repo, so nothing is lost.

## Check it works

With Blender open and the server started (PowerShell):

```powershell
Test-NetConnection localhost -Port 9876
```

In a new session, the `blender` tools should be listed; ask for
"scene info" as a first call.

If the client reports the `blender` server as `CONNECTION_CLOSED`, `uvx` is probably not on its
PATH (uv was installed after the client started): restart the client. Meanwhile
`chroma/blender-smoke/src/bl.py` sends the same commands straight to the add-on socket
(`python -I bl.py ping`, `... code script.py`).

## Exporting into the repo

Blender writes straight into the repo: `chroma\<job>\assets\...`
Export glTF binary (`.glb`) for three.js.

## Safety and licences

- The `execute_blender_code` tool runs arbitrary Python inside Blender. Save your
  Blender work first. `BLENDER_MCP_SAFE_MODE=1` (add to `env` in `.mcp.json`) validates scripts
  and blocks file/network/process access while still allowing modelling, import and export.
- Telemetry: off via `DISABLE_TELEMETRY=true`. Content telemetry is opt-in in the add-on
  preferences; leave it unticked.
- Poly Haven: CC0. Poly Pizza: ~69% CC-BY, so record the credit (the add-on writes
  `polypizza_attribution` onto imported objects). Copy credits into the job's `notes.md`.
- Sketchfab: per-model licences; check before any public use.

## Updating

```bash
uvx mcp-for-blender@latest update   # then re-pin the version in .mcp.json and this file
```

## Running from WSL instead

`dev/scripts/blender-mcp.sh` is the old launcher for an AI client in WSL with Blender on
Windows. It needs mirrored networking (`wslinfo --networking-mode`) and maps the server's
temp folder to one Windows can see. Not used by the Windows setup.
