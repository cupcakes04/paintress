# Routing

Two steps, in this order. **Pick the form before the tool.** The tool list must never
drive what gets made.

## Step A: takeaway → form

Read the takeaway sentence and ask what kind of understanding it asks for.

| Form | The takeaway is about... | Typical visual |
|---|---|---|
| `comparison` | A vs B (vs C) | side-by-side, overlay, small multiples |
| `change-over-time` | how something evolves | animation, scrubbable timeline, trace plot |
| `mechanism` | how or why something works, step by step | staged animation, build-up diagram |
| `spatial` | where things are, geometry, motion in space | 2D/3D scene, map, camera view |
| `structure` | parts and relations | diagram, graph, exploded view |
| `distribution` | spread, uncertainty, many samples | histogram, fan of trajectories, density |
| `explore` | "see for yourself", the viewer tests the claim | sliders, draggable parameters, sandbox |
| `story` | a sequence of events or an argument with an arc | scenes, narration, cuts |
| `showcase` | "this exists and looks good" | hero render, reel, promo |

Many takeaways combine two forms (e.g. `comparison` + `change-over-time`). Name the
primary one; it decides the backend.

## Step B: form × venue × interaction × truth → backend

Rough first draft, to be corrected by real jobs. ✅ = backend file is written,
◻ = stub (falls back to the nearest ✅ or a hand-off; say so).

| Venue / interaction | Good backends |
|---|---|
| slide or video, `none` | ✅ `manim` (mechanism, maths, change-over-time; tested) · ◻ `motion-canvas` · ◻ `remotion` (story, longer edits) |
| web, `scrub` or `explore` | ✅ `web-interactive` (D3, canvas, three.js in one HTML file) |
| web or live, `play` | ◻ `r3f-rapier` (3D, physics feel) · ✅ `web-interactive` for 2D |
| showcase, 3D, then video | ✅ `web-interactive` (three.js) + frame capture → MP4 (proven on aras-showcase) |
| data or simulation replay, any | ◻ `rerun` (logs, sensors, 3D, camera streams) · ✅ `web-interactive` for small data |
| showcase, still or short | ◐ `blender` via blender-mcp: asset stage proven (source, pose, mount, export GLB); Blender renders not yet tried |
| story / film | ◻ hand-off: lemo-opuscar |
| pixel-art game effects | ◻ hand-off: pixelfx |
| product or promo video | ◻ hand-off: video-shotcraft |
| audio-driven (beat-synced) | ◻ `remotion` + librosa for beat times |

### Tie-breakers

1. `truth` = `data-true` or `model-true` → prefer backends where data drives the
   motion directly (manim, web-interactive, rerun) over hand-tuned animation tools.
2. Faster feedback wins when two backends fit equally: web-interactive renders and
   screenshots in seconds; video backends take minutes.
3. Prefer what the user can open and share without installing anything.
4. `play` with real physics claims → render with a game engine but simulate with the
   user's model. Game physics is tuned to look right, not to be right.

### Hand-offs

A hand-off backend means: Paintress still owns intake, Brief, assets and review. It
passes the Brief (translated into that skill's terms) to the external skill, then
reviews the result against the Brief. If the external skill isn't installed, say so
and offer the nearest ✅ backend.

## Kit plan

After picking the backend, decide how deep to go into each available tool (step 0 listed
them). Write it into the Brief's `kit:` and say it in the route checkpoint:

| Bucket | Meaning | Effort |
|---|---|---|
| `deep` | The job depends on it: engine, asset tool, or a craft guide whose rules apply | Read its entry docs and the parts the job touches before building; run its review checklist at the end (review step 2b) |
| `outs` | Plausible fallback if the primary route fails (a beat, an asset, a render) | Know what it can do and its entry file; read only if invoked |
| `not_used` | Doesn't fit this job | One line of reason, so the choice is visible |

Revisit the plan when something fails or the route changes; move tools between buckets and
log it in `notes.md`.

## Say it in two lines

After routing, tell the user: the form, the backend, and one runner-up with why it
lost. Example: "A comparison, built as an interactive web page. Runner-up: a Manim
animation, but your viewers need to click into the examples."
