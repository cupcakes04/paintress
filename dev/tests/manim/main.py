"""Backend check for plugin/skills/paintress/backends/manim.md.

Follows the file's skeleton and claims: one takeaway, data drives motion through a
ValueTracker + always_redraw (no hand keyframes), style tokens from styles/default (dark),
hold on the takeaway frame. Text, not MathTex (no LaTeX on this machine).

    uv run --with manim manim -ql dev/tests/manim/main.py Main -o draft
"""
from manim import *
import numpy as np

BG, FG, MUTED, ACCENT, SERIES = "#0D1117", "#E6EDF3", "#8B949E", "#D9480F", "#1F6FEB"
config.background_color = BG

# "data": a damped response sampled at 100 Hz, as if loaded from a CSV
T = np.linspace(0, 6, 601)
Y = np.exp(-0.6 * T) * np.cos(3.2 * T)


class Main(Scene):
    def construct(self):
        title = Text("It settles because each swing loses energy", font_size=34, color=FG).to_edge(UP)
        axes = Axes(x_range=[0, 6, 1], y_range=[-1, 1, 0.5], x_length=10, y_length=4.5,
                    axis_config={"color": MUTED, "stroke_width": 2}).shift(DOWN * 0.4)
        self.play(FadeIn(title), Create(axes), run_time=1.2)

        t = ValueTracker(0.0)

        def trace():
            n = max(2, int(t.get_value() * 100) + 1)
            return axes.plot_line_graph(T[:n], Y[:n], add_vertex_dots=False, line_color=SERIES, stroke_width=4)

        def head():
            n = int(t.get_value() * 100)
            return Dot(axes.c2p(T[n], Y[n]), color=ACCENT, radius=0.08)

        def envelope():
            n = max(2, int(t.get_value() * 100) + 1)
            return axes.plot_line_graph(T[:n], np.exp(-0.6 * T[:n]), add_vertex_dots=False, line_color=MUTED, stroke_width=2)

        curve, dot, env = always_redraw(trace), always_redraw(head), always_redraw(envelope)
        self.add(env, curve, dot)
        self.play(t.animate.set_value(6.0), run_time=4, rate_func=linear)

        label = Text("energy envelope", font_size=24, color=MUTED).next_to(axes.c2p(1.2, np.exp(-0.72)), UR, buff=0.15)
        self.play(FadeIn(label), Indicate(dot, color=ACCENT), run_time=0.8)
        self.wait(2)   # hold the takeaway frame (backend rule: never end on motion)
