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
of the file; pass them as `color=`. Map the pack's `motion` timing to `run_time` values.

Fonts: Manim (Pango) sees only system fonts, and **an unknown `font=` silently falls back**
(often to a serif). Register the pack's font file first, then use its family name:

```python
import manimpango
manimpango.register_font("fonts/Inter.ttf")   # returns True; check manimpango.list_fonts()
Text("…", font="Inter")
```

## Render

Without a global install, prefix with `uv run --with manim`. Send output straight to the job:

- Draft: `manim -ql src/main.py Main -o draft --media_dir out/media` (480p15)
- Final: `manim -qh src/main.py Main -o final --media_dir out/media` (1080p60)
- Single still: add `-s` (saves the last frame as PNG under `out/media/images/`)

Measured (WSL2, CPU, an 8 s scene with three redrawn line graphs): draft 4.4 s, final 17.7 s.
A `SyntaxWarning` from `pydub` on start-up is harmless.

## Previews

Key frames from the draft video:

12 frames spread over the actual duration (a fixed `fps=1/2` leaves most of the grid
black on short clips):

```
v=out/media/videos/main/480p15/draft.mp4
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
ffmpeg -i "$v" -vf "fps=12/$d,scale=480:-1,tile=4x3" -frames:v 1 out/frames/contact.png
```

Plus `-s` stills for the takeaway frame.

## Pitfalls

- Tutorials and LLM memory mix `manimgl` (3b1b) and Community APIs: check names
  against the installed version (`vendor/engines/manim/` in this repo during development).
- Text overlapping as objects move: use `next_to`/`arrange` instead of absolute coordinates.
- Everything animating at once. One change at a time; the viewer's eye follows one motion.
- Ending on motion. Always hold the final takeaway frame.
- Silent font fallback (see Style in): check the still before rendering finals.
- `always_redraw` rebuilds every frame; for long traces keep the data arrays small or
  slice them (redrawing 600 points × 3 lines was fine).
