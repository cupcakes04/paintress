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

## Sourcing notes (learned on jobs)

- Poly Haven (CC0, no key) is props, nature, HDRIs and textures: **no vehicles, no people**.
  For those use Poly Pizza (free key; low-poly; CC0 or CC-BY) or Sketchfab (free key; per-model licences).
- Quaternius rigs from Poly Pizza import with ~6 mm bones: Blender IK can't reach; solve limbs by hand.
- Sound effects: shotcraft's `assets/scripts/sfx-source.py` searches and downloads Freesound with no
  key (CC0 by default) and writes a manifest + credits. Run with `python3 -I`, from the skill root.
- Music: shotcraft bundles Mixkit tracks (`assets/audio/bgm/`, licence table in `ATTRIBUTION.md`).
  Beat grid / drop: librosa via `uv run --with librosa --with numpy`.

## Set up on this machine (as of 2026-12-04)

| Ready | Not set up |
|---|---|
| node, npm, python3, ffmpeg, uv, Playwright Chromium (per job `src/`), three.js (per job); **Blender 5.3 (Windows) + mcp-for-blender 2.5.0**, setup in `dev/setup-blender-mcp.md`; manim 0.22.1 via `uv run --with manim` (system libs installed: cairo, pango) | LaTeX (`MathTex` needs it; use `Text` otherwise) |
