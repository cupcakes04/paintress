# Backend: manim

Manim Community Edition: Python scenes rendered to video or images. Best for
precise, maths-flavoured explanations that build up step by step.

## Good for

- Forms: `mechanism`, `change-over-time`, `comparison`, `structure` (diagrams that build).
- Venue: video, slide (embedded MP4 or GIF), print (single frame as PNG/SVG).
- Interaction: `none`.
- Truth: all three; data or model code drives `ValueTracker`s and plotted curves.

## Needs

`manim --version` (Manim Community, the `manim` package; **not** `manimgl`, which has a
different API). On Debian/Ubuntu (incl. WSL) Manim builds against system libraries first:
`sudo apt install build-essential python3-dev libcairo2-dev libpango1.0-dev pkg-config`
(from Manim's own `docs/source/installation/uv.md`); without them `manimpango` fails with
"cairo.h not found", on Python 3.11 and 3.12 alike. Then `uv run --with manim manim ...`. `ffmpeg` for previews. LaTeX only if the scene uses `Tex`/`MathTex`:
check with `latex --version`; without it, use `Text` and say equations are plain text.

## Skeleton

```python
from manim import *
import numpy as np

class Main(Scene):
    def construct(self):
        # 1. set up static context (axes, labels), 2. animate the change that carries
        #    the takeaway, 3. hold on the takeaway frame for at least 2 s.
        axes = Axes(x_range=[0, 10, 1], y_range=[0, 1, 0.25])
        self.play(Create(axes))
        self.wait(2)
```

One scene per takeaway. If the piece has several beats, use several scenes and join
them, rather than one long `construct`.

## Data in

Load data with `numpy`/`pandas` at the top of the file. Drive motion with a
`ValueTracker` for time and `always_redraw` for objects that depend on it, so every
frame is computed from the data, not keyframed by hand.

## Style in

Set `config.background_color` and define the pack's palette as constants at the top
of the file; pass them as `color=`. Fonts: `Text(..., font=...)` only for fonts
installed on the machine. Map the pack's `motion` timing to `run_time` values.

## Render

- Draft: `manim -ql src/main.py Main -o draft` (480p, fast)
- Final: `manim -qh src/main.py Main -o final` (1080p)
- Single still: add `-s` (saves the last frame as PNG)

Move the result from `media/` to `out/`.

## Previews

Key frames from the draft video:

```
ffmpeg -i out/draft.mp4 -vf "fps=1/2,scale=480:-1,tile=4x3" -frames:v 1 out/frames/contact.png
```

Plus `-s` stills for the takeaway frame.

## Pitfalls

- Tutorials and LLM memory mix `manimgl` (3b1b) and Community APIs: check names
  against the installed version (`vendor/engines/manim/` in this repo during development).
- Text overlapping as objects move: use `next_to`/`arrange` instead of absolute coordinates.
- Everything animating at once. One change at a time; the viewer's eye follows one motion.
- Ending on motion. Always hold the final takeaway frame.
