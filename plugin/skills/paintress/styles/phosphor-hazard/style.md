# Style: phosphor-hazard

Mood: clinical, tense, procedural. A machine reasoning in public. First used on
aras-showcase (picked by the user over two alternatives; promoted on the user's request).

Reference it grew from: an anime command-centre decision screen (three systems voting).
**Qualities only.** Never that show's names, logos, frame-for-frame panel layouts, or kanji.

Use when: a system decides, alerts or votes; safety, monitoring, control rooms; anything
that should feel like an instrument rather than an ad.

## Tokens

```yaml
colour:
  bg: "#000000"             # true black
  line: "#ff6a1a"           # hazard orange: structure, rules, headings, values at rest
  lineDim: "#6e2a07"        # grids, lane lines, background objects
  fill: "#050302"           # near-black fills behind edges
  yes: "#79ffad"            # phosphor green: ONLY an affirmative state (agree, locked, clear)
  no: "#ff2b2b"             # reject, threat, danger
  onYes: "#050505"          # text on green or red fills
  hw: "#ffd2b0"             # highlight for the subject's own parts
type:
  heading: "heavy condensed serif (Noto Serif, wdth 62.5, wght 900)"
  label: "heavy grotesque, all caps, '·N' indices (Archivo, wdth 112, wght 850)"
  mono: "terminal readouts, KEY : VALUE (JetBrains Mono 600)"
shape:
  panels: chamfered (cut corners), 4 px stroke; double rules under headings (7 px + 2 px)
  connectors: thick bars (16 px) between panels and a central label
light:
  bloom: 0.35 (threshold 0.55, so only bright lines glow)
  scanlines: 0.10, vignette
motion:
  cuts: hard
  state change: 0.18 s pop (scale 1.07 → 1) with a white flash
  values: roll from glyphs to the real value
  lock-on: corners fly in, overshoot 2.2 → 0.94 → 1 in 0.33 s
scene:
  3D: dark fills + orange edges (EdgesGeometry, 25°), no shading
```

## Do
- Spend green only on what is true *now* (a yes vote, a locked value). The rest is orange.
- Keep text on black or on dark plates, never over the wireframe.
- Let one panel arrangement (e.g. voters around a centre) carry the idea.

## Don't
- Use green or red decoratively.
- Add kanji or fake Japanese; the look stands without it.
- Glow everything: bloom only the brightest lines.

`swatch.jpg`: the approved key frame from aras-showcase.
