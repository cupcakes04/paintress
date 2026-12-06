# Style: default

Mood: calm, clear, technical. The content is the hero; nothing decorative.

Use when: nothing in the Brief asks for a particular look. Works for explainers,
data, slides and web.

## Tokens

```yaml
colour:
  bg: "#FAFAF7"
  fg: "#1F2328"
  muted: "#6E7781"
  accent: "#D9480F"          # one accent: the takeaway's colour
  series: ["#1F6FEB", "#D9480F", "#0598BC", "#BF8700", "#9A3FC9", "#2DA44E"]   # order matters: see below
  series_any_pair: ["#D9480F", "#0598BC", "#9A3FC9"]   # scatter, maps: any two may touch
  good: "#2DA44E"
  bad: "#CF222E"
  dark:                       # for video and dark slides
    bg: "#0D1117"
    fg: "#E6EDF3"
    muted: "#8B949E"
type:
  font-display: "Inter, system-ui, sans-serif"
  font-body: "Inter, system-ui, sans-serif"
  font-mono: "JetBrains Mono, ui-monospace, monospace"
  scale: { title: 2.0, body: 1.0, label: 0.8 }   # relative to the venue's base size
space:
  unit: 8px
  density: generous
motion:
  fast: 0.3s
  normal: 0.8s
  slow: 1.6s
  easing: ease-in-out
  feel: calm
shape:
  radius: 6px
  stroke: 2px
  fill: flat
```

## Do

- Grey for context, `accent` for the one thing the takeaway is about.
- Label lines directly instead of using a legend when there are four or fewer.

## Don't

- Use every `series` colour at once when two would do.
- Rely on red vs green alone; add a shape or label.

## Colour-blind check (2026-12-06)

Measured, not eyeballed: OKLab ΔE under simulated protan/deutan vision, on `bg` and `dark.bg`.

- `series` **in this order** passes for lines and bars, where each colour sits next to its
  neighbour in the list: worst adjacent pair ΔE 19.9 (target ≥ 8). Assign colours in order;
  don't reorder or cycle them.
- When **any two** colours can sit side by side (scatter, maps), only `series_any_pair` passes
  (worst ΔE 10.5). Need more groups than that: facet into small multiples, or add shape.
- `good` vs `bad` is ΔE 7.2 for red-green colour-blind viewers: legal only with an icon or a
  label beside the colour, never colour alone.

If you change a colour, re-run a CVD check (e.g. the dataviz skill's palette validator, if
installed) before using it.
