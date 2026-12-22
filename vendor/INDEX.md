# Kit index: what each vendored tool can do

"Know" level: enough to route and to spot when a tool already solves a sub-problem.
Read deeper (entry file) only for the tools a job actually uses. Keep this file current
when a submodule is added, updated, or set up on this machine.

## Engines

| Tool | Can do | Reach for it when | Needs at runtime | Entry |
|---|---|---|---|---|
| manim | Precise maths/diagram animation → MP4/PNG/SVG | mechanism, equations, step-by-step builds | `pip install manim`, ffmpeg; LaTeX for `MathTex` | `engines/manim/docs/source/`, `example_scenes/` |
| motion-canvas | Coded 2D animation in TypeScript, with a timeline editor | explainers needing exact timing, diagrams, typography | Node; npm project | `engines/motion-canvas/packages/docs/` |
| remotion | React components → video; programmatic editing, long cuts, audio | trailers, edits, anything video-length with sound | Node; **licence: free for individuals/small teams only** | `engines/remotion/packages/docs/` |
| d3 | Data → SVG/Canvas: scales, axes, layouts, transitions | data-true charts and interactive data pieces | browser | `engines/d3/docs/` |
| react-three-rapier | Rigid-body physics in React Three Fiber | playable 3D toys, physical "feel" (not physics truth) | React + R3F stack | `engines/react-three-rapier/readme.md` |
| blender-mcp | Claude drives Blender: model, light, render; **source models** from Poly Haven / Sketchfab / Poly Pizza; **generate** 3D models (Meshy, Tripo, Hyper3D Rodin, Hunyuan3D; premium or own API keys) | any real 3D asset you'd otherwise hand-model in code (vehicles, people, props); hero renders | Blender + the add-on running, MCP server connected to Claude Code | `engines/blender-mcp/README.md` |
| librosa | Audio analysis: beats, onsets, tempo, spectra | cutting picture to music | Python | `engines/librosa/docs/` |
| rerun | Log and replay multimodal data (3D, images, time series) on one timeline | robotics/CV data replay, debugging-style visuals | Python/Rust SDK + viewer | `engines/rerun/README.md`, `examples/` |

## Skills (hand-off or knowledge source)

| Skill | Can do | Reach for it when | Entry |
|---|---|---|---|
| lemo-opuscar | Film direction in code: ~80 film styles, each a full `STYLE.md` (look, materials, colour, type, camera, native moves); director's workflow; render technique; CC0 Poly Haven assets in `core/assets/` | short films, any time-based piece needing a strong look; picking a film look | `DIRECTOR.md`, `TECHNIQUE.md`, `styles/*/STYLE.md` (docs CC BY-NC: follow, don't copy) |
| video-shotcraft | Remotion product-promo pipeline: 124 shot recipe cards (camera, data, opening, outro, typography, effects, transitions), aesthetic rules, SFX/BGM sourcing, co-creation checkpoints | product/promo videos; any single shot needing a proven motion recipe | `SKILL.md`, `references/aesthetic-rules.md`, `references/shots/` |
| pixelfx | 244 code-drawn pixel-art effects; drop into browser games; sprite sheet export | pixel-art games or effects | `skills/pixelfx/SKILL.md` |
| text-to-cad | Real CAD as build123d Python (exact solids, mm): parts, assemblies, **joints and mechanism poses**, exact interference check, explode/reveal animations baked into the GLB; exports STEP/GLB/STL; Blender renders (stills, turntables, mechanism films, headless `bpy`); URDF/SRDF/MJCF from the CAD. Also manufacturing checks, drawings, FEA, PCB (not ours) | an object that must be **correct**: a real or engineered mechanism, parts that fit and move; robot descriptions | `skills/cad/SKILL.md`, `skills/render/SKILL.md`, `skills/robot-simulation/SKILL.md` |
| blender-by-parts (in blender-to-web) | An **invented**, highly detailed object built in Blender from a numbers file (`parts.json`): parts inspector before building, one builder agent per section in parallel, assembly check by numbers, blind judges against a reference, film render on own or rented GPUs. Costly (his engine: 34 agents, ~9 h) | a cinematic hero object that only has to look right; no CAD exists | `skills/blender-by-parts/SKILL.md`, `references/lessons.md` |
| blender-to-web | Any Blender model → live three.js page that keeps the render's look: `web.json` contract first, cut what can't be seen, bake materials, per-part colour, named sections (pull apart), page patterns (film hero dissolving into live 3D, teardown) | putting a 3D model (from either of the above, or sourced) on a web page | `skills/blender-to-web/SKILL.md`, `references/heavy-model.md`, `page-patterns.md` |

## Where 3D geometry comes from (by the Brief's truth)

| Truth | Source | Then |
|---|---|---|
| data-true / model-true, CAD exists | the real CAD (import it; **never re-model**) | Blender for look; blender-to-web for a page |
| illustrative, but fit or motion must be believable (explode, joints) | text-to-cad (build123d) | its render skill or Blender; GLB to blender-to-web |
| illustrative, looks only (hero film) | blender-by-parts | its own render; blender-to-web for a page |
| props, people, set dressing | blender-mcp sourcing/generation | — |

## Sourcing notes (learned on jobs)

- Poly Haven (CC0, no key) is props, nature, HDRIs and textures: **no vehicles, no people**.
  For those use Poly Pizza (free key; low-poly; CC0 or CC-BY) or Sketchfab (free key; per-model licences).
- Quaternius rigs from Poly Pizza import with ~6 mm bones: Blender IK can't reach; solve limbs by hand.
- Sound effects: shotcraft's `assets/scripts/sfx-source.py` searches and downloads Freesound with no
  key (CC0 by default) and writes a manifest + credits. Run with `python3 -I`, from the skill root.
- Music: shotcraft bundles Mixkit tracks (`assets/audio/bgm/`, licence table in `ATTRIBUTION.md`).
  Beat grid / drop: librosa via `uv run --with librosa --with numpy`.

## Set up on this machine (as of 2026-12-06)

**Moved to native Windows on 2026-12-22.** Found there: node, npm, Python 3.10, ffmpeg, uv, Blender 5.3 +
mcp-for-blender 2.5.0. The rest of this table was checked in WSL only: Playwright Chromium, manim and
each job's `node_modules` need installing on Windows when a job first needs them.

| Ready | Not set up |
|---|---|
| node, npm, python3, ffmpeg, uv, Playwright Chromium (per job `src/`), three.js (per job); **Blender 5.3 (Windows) + mcp-for-blender 2.5.0**, setup in `dev/setup-blender-mcp.md`, **tested end to end 2026-12-22** (source, render, GLB export; Poly Haven must be ticked in the add-on panel); manim 0.22.1 via `uv run --with manim` (system libs installed: cairo, pango) | LaTeX (`MathTex` needs it; use `Text` otherwise); text-to-cad's `cad` CLI (`uv tool install cad`; first render run downloads bpy, 260–430 MB); blender-by-parts' headless Blender from WSL (untested against the Windows install) |
