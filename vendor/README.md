# vendor/

Git submodules, all shallow. **Reference material for developing Paintress**: source,
docs and examples to read when writing a backend or a recipe. The plugin never needs
them at runtime, and people installing the plugin don't get them.

**This is a reading list, not a menu.** Routing picks a form from the Brief first,
then a backend. A repo being here is not a reason to use it. See
`plugin/skills/paintress/references/routing.md`.

## Engines (libraries)

| Path | Upstream | What for | Licence |
|---|---|---|---|
| `engines/manim` | ManimCommunity/manim | maths and explainer animation | MIT |
| `engines/motion-canvas` | motion-canvas/motion-canvas | coded animation in TypeScript | MIT |
| `engines/remotion` | remotion-dev/remotion | React to video, longer edits | **Remotion License**: free for individuals and small companies; a company licence is required for larger for-profits |
| `engines/d3` | d3/d3 | data-driven web graphics (`docs/` has the API) | ISC |
| `engines/react-three-rapier` | pmndrs/react-three-rapier | 3D physics in React Three Fiber | MIT |
| `engines/blender-mcp` | ahujasid/blender-mcp | Claude drives a local Blender | MIT |
| `engines/librosa` | librosa/librosa | audio analysis, beat times | ISC |
| `engines/rerun` | rerun-io/rerun | replaying logs, sensors, 3D, camera streams | MIT / Apache-2.0 |

## Skills (existing Claude skills, for hand-off backends)

| Path | Upstream | Entry | Licence |
|---|---|---|---|
| `skills/lemo-opuscar` | lemomo-ai/lemo-opuscar | `plugin/skills/lemo-opuscar/SKILL.md` | code MIT; **docs and style prompts CC BY-NC 4.0**; demo films CC BY 4.0 |
| `skills/pixelfx` | patch-gg/pixelfx | `skills/pixelfx/SKILL.md` | MIT |
| `skills/video-shotcraft` | Vincentwei1021/video-shotcraft | `SKILL.md` | Apache-2.0 |
| `skills/blender-to-web` | cth9191/blender-to-web | `skills/blender-by-parts/SKILL.md`, `skills/blender-to-web/SKILL.md` | MIT |
| `skills/text-to-cad` | earthtojake/text-to-cad | `skills/cad/SKILL.md` (plugin: `.claude-plugin/`) | MIT |

To *use* one of these skills, install it as a plugin from its upstream. These copies
are for reading how it works.

## Rules

- Don't edit files under `vendor/`. Change upstream or work around it in Paintress.
- Don't copy text from a CC BY-NC source (Lemo-Opuscar's Markdown) into this repo.
- Code copied from an MIT/ISC/Apache source keeps its licence notice.

## Commands

```
git submodule update --init --depth 1          # after cloning Paintress
git submodule update --remote --depth 1 <path> # move one to its latest upstream
```

`engines/remotion` is about 600 MB even shallow. Skip it with
`git submodule update --init --depth 1 -- $(git config -f .gitmodules --get-regexp path | awk '{print $2}' | grep -v remotion)`
if you don't need it.
