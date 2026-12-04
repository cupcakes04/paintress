# Backend: web-interactive

One self-contained HTML file: open it, share it, embed it in a slide tool that takes
a URL. Uses plain JS with D3 (data), Canvas 2D (many moving things), or three.js (3D)
as needed.

## Good for

- Forms: `explore`, `comparison`, `distribution`, `change-over-time` (scrubbable),
  `structure`, small `spatial`.
- Venue: web, live; slide if the slide tool can embed a page.
- Interaction: `none`, `scrub`, `explore`, simple `play` (2D).
- Truth: all three. Small data (≲ 5 MB) inlined as JSON; bigger: load from a sibling file.

## Needs

A browser. For previews: Node + Playwright (`npx playwright --version`), or ask the
user to open the file and screenshot.

## Skeleton

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<style>
  :root { /* style pack tokens go here, see "Style in" */ }
  body { margin: 0; font-family: var(--font-body); background: var(--bg); color: var(--fg); }
</style>
</head>
<body>
<main id="app"></main>
<script type="module">
  // Pin versions. Prefer one library; add another only if the form needs it.
  import * as d3 from "https://cdn.jsdelivr.net/npm/d3@7/+esm";
  const DATA = /* inlined JSON from the Brief's data */ [];
  // state → render(state); every control updates state, then calls render.
</script>
</body>
</html>
```

If the piece must work offline (`constraints.other`), inline the library instead of
using the CDN.

## Data in

Convert the Brief's data to JSON with a short script kept in `src/prepare.*`, so the
transformation is reviewable. Never hand-edit numbers into the HTML.

## Style in

Map the style pack's tokens to CSS custom properties in `:root`; read them in JS with
`getComputedStyle` for canvas and SVG fills. Motion durations come from the pack's
`motion` tokens.

## Render

The HTML file *is* the artifact: `out/index.html` (plus any data file next to it).

## Previews

With Playwright: load the file at the venue's viewport (e.g. 1280×720 for a slide,
390×844 for phone), screenshot the default state, then script the 1–2 interactions
named in the Brief's `success` and screenshot each. Save to `out/frames/`.

## Pitfalls

- Text sized for a laptop is unreadable on a projector: check at the real venue size.
- Too many controls. One or two sliders that test the takeaway beat a control panel.
- SVG with more than a few thousand elements gets slow: switch those layers to Canvas.
- `file://` blocks `fetch` of sibling files in some browsers: inline the data, or say
  the page needs to be served.

## Learned on jobs

From aras-showcase (3D showcase + trailer):
- **One timeline, pure function of time.** `at(t)` returns scene, camera and HUD state; the
  player, scrubbing and capture all call it, so they always agree. Keep a separate world clock
  when the story stops time (freeze, slow motion) while the camera keeps moving.
- **HUD as SVG in a fixed 1920×1080 design space**, regenerated per frame from state; project
  3D anchors to screen for brackets and callouts. Put text on dark plates, never on the subject.
- **Models from Blender as one GLB** with meaningful node names; style by name in three.js
  (edges over dark fills for line looks).
- **Video = frame-exact capture.** `?capture=1` disables the UI; `window.__setT(t)` renders one
  frame; Playwright screenshots every frame (Chromium flags: `--use-angle=swiftshader
  --enable-unsafe-swiftshader`); ffmpeg encodes. Slow (~1 s/frame) but deterministic.
- **ES modules + fetch need a server** (`python3 -m http.server`); `file://` won't load.
- **Audio in the player:** the picture clock leads and the audio re-syncs on drift; browsers
  need a click before sound plays.

