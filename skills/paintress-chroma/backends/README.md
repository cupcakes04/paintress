# Backends

A backend turns a **Brief + a style pack** into an artifact. One file per backend.

## Contract

Every backend file must say:

1. **Good for**: which forms, venues and interactions it serves, and which `truth` levels.
2. **Needs**: what must be installed, and how to check (one command).
3. **Skeleton**: the smallest working source to start from.
4. **Data in**: how data from the Brief drives the visual (for `data-true` / `model-true`).
5. **Style in**: how the style pack's tokens map to this engine (colours, fonts, timing).
6. **Render**: the exact commands for draft and final quality, into `out/`.
7. **Previews**: how to get the key frames `references/review.md` requires.
8. **Pitfalls**: the mistakes that keep happening with this engine.

Backends never decide *what* to show; that's settled in the Brief. If a backend
can't satisfy the Brief, it says so and stops instead of quietly changing the Brief.

## Status

| Backend | File | State |
|---|---|---|
| web-interactive | `web-interactive.md` | v1, used on aras-showcase (3D + trailer) |
| manim | `manim.md` | v1, tested: install, data-driven scene, draft/final/still, previews |
| motion-canvas | | stub |
| remotion | | stub (check licence: free for individuals and small teams only) |
| r3f-rapier | | stub |
| rerun | | stub |
| blender | | partial: used as the asset stage (source/pose/export) on aras-showcase; no render backend file yet |
| hand-off: lemo-opuscar | | stub |
| hand-off: pixelfx | | stub |
| hand-off: video-shotcraft | | stub |
| hand-off: text-to-cad | | stub |
| hand-off: blender-by-parts | | stub |
| hand-off: blender-to-web | | stub |

To add one: copy the contract headings above into `<name>.md`, fill them in from a
real job, then flip its row here and in `references/routing.md`. Engine sources for
reading are in this repo's `vendor/` (development only; never require them at runtime).
