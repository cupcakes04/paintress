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
  series: ["#1F6FEB", "#D9480F", "#2DA44E", "#8250DF", "#BF8700", "#0598BC"]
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

The palette is a first draft and hasn't been checked for colour-blind safety yet.
Check it before the first public release.
