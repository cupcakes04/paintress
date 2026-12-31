# The Brief

The Brief is the contract between the core and the backends. It is medium-agnostic:
nothing in it names an engine except `route.backend`, which is filled in at step 3.

Write it as `brief.yaml` in the job folder. Keep it current: when a decision changes,
change the Brief, then the build.

```yaml
id: detector-night-misses         # kebab-case job slug
takeaway: >                        # REQUIRED. One sentence the viewer could say afterwards.
  The detector's misses cluster in night-time images; daytime accuracy is fine.
audience:                          # REQUIRED
  who: product team
  knows: what the detector does; not how it's evaluated
venue:                             # REQUIRED
  where: web                       # slide | web | video | print | live | game
  duration_or_size: one page, laptop screen
  interaction: explore             # none | scrub | explore | play
truth: data-true                   # REQUIRED. see below
data:                              # what drives the visual, if anything
  - name: eval_results
    path: data/eval.csv
    description: one row per image; timestamp, lighting, hit/miss, confidence
assets:                            # see assets.md
  - need: sample image thumbnails
    source: provide                # provide | generate | placeholder
    status: requested              # todo | requested | ready
style:
  references:                      # what the user has seen and liked; names or image paths
    - "a clean news-graphics look, like a newspaper data desk"
  qualities: []                    # filled by you: what was taken from the references
  pack: auto                       # auto | <name in styles/>
  notes: ""
constraints:
  deadline: ""
  effort: polish                   # sketch | polish
  other: []                        # e.g. "must run offline", "under 10 MB"
success:                           # checkable statements, used in review
  - Miss rate by hour of day is the first thing seen
  - Clicking a bar shows example missed images
route:                             # filled at step 3
  form: comparison
  backend: web-interactive
  pitched:                         # the directions offered, and why the pick won
    - interactive bars by hour, click for examples (picked: viewers need to explore)
    - manim walk-through of three failure cases (rejected: venue needs exploring)
kit:                               # filled at step 3, see routing.md → Kit plan
  deep: [d3]                       # read before building; run their review checklists
  outs: [manim]                    # known fallbacks, read only if needed
  not_used:
    - remotion: no video in this venue
```

## `truth` levels

| Value | Meaning | Allowed to |
|---|---|---|
| `data-true` | Every mark traces to data the user provided. | Resample, smooth (declared), restyle. Never invent points. |
| `model-true` | Driven by equations or a simulation (the user's, or one you write from their stated model). | Simplify visuals; the motion must come from the model. |
| `illustrative` | Conveys the idea; numbers and motion may be made up. | Anything that serves the takeaway. Label it as illustrative if the audience could mistake it for results. |

If the user doesn't know, ask: "Will anyone check the numbers in this?" Yes → at least `model-true`.

## Required before routing

`takeaway`, `audience.who`, `venue.where`, `truth`. Everything else may be filled in later.
