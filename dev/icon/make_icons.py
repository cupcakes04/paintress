"""Paint the plugin icon variants as SVG (no AI images, no source artwork).
Qualities borrowed from the user's references: halo arc, light ribbons, drips, flecks,
painterly texture. Run: python3 dev/icon/make_icons.py → dev/icon/out/<name>.html
(rendered to PNG by dev/icon/render.mjs)."""
import random
from pathlib import Path

OUT = Path(__file__).parent / "out"; OUT.mkdir(exist_ok=True)

FILTERS = """
<filter id="rough" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="0.01 0.035" numOctaves="3" seed="4"/>
  <feDisplacementMap in="SourceGraphic" scale="16"/>
</filter>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
  <feGaussianBlur stdDeviation="18" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="softglow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="9"/>
  <feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.55 0"/></filter>
"""
# one brushstroke = a tapered lens from lower-left to upper-right, plus thinner strands
RIBBON = "M 190 812 C 330 620, 540 380, 846 198 C 780 360, 600 610, 318 856 Z"
STRANDS = ["M 260 840 C 420 640, 600 460, 860 250 C 700 470, 520 650, 300 860 Z",
           "M 170 770 C 320 590, 500 390, 800 190 C 650 360, 480 560, 200 790 Z"]


def flecks(seed, n, colors, area=(140, 140, 884, 884), size=(6, 22)):
    r = random.Random(seed); out = []
    for _ in range(n):
        x, y = r.uniform(area[0], area[2]), r.uniform(area[1], area[3])
        w, h = r.uniform(*size), r.uniform(size[0] / 3, size[1] / 2.5)
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="2" fill="{r.choice(colors)}" '
                   f'opacity="{r.uniform(0.5, 0.95):.2f}" transform="rotate({r.uniform(-60, 60):.0f} {x:.0f} {y:.0f})"/>')
    return "\n".join(out)


def drips(seed, n, color, opacity=0.35):
    r = random.Random(seed); out = []
    for _ in range(n):
        x = r.uniform(170, 860); y0 = r.uniform(120, 520); L = r.uniform(120, 420); w = r.uniform(2, 7)
        out.append(f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w:.1f}" height="{L:.0f}" fill="{color}" opacity="{r.uniform(0.15, opacity):.2f}"/>')
    return "\n".join(out)


def sparks(seed, n, colors):
    r = random.Random(seed); out = []
    for _ in range(n):
        t = r.random(); x = 236 + (812 - 236) * t + r.gauss(0, 70); y = 792 + (232 - 792) * t + r.gauss(0, 70)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(2, 7):.1f}" fill="{r.choice(colors)}" opacity="{r.uniform(0.5, 1):.2f}"/>')
    return "\n".join(out)


def svg(body, bg):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs>{FILTERS}
<clipPath id="tile"><rect width="1024" height="1024" rx="200"/></clipPath>
<linearGradient id="gold" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#b8611a"/><stop offset="0.55" stop-color="#ffd27a"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
<linearGradient id="crimson" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#5a0f24"/><stop offset="0.6" stop-color="#d0263a"/><stop offset="1" stop-color="#ff8a6a"/></linearGradient>
<radialGradient id="navy" cx="0.55" cy="0.42" r="0.75"><stop offset="0" stop-color="#2a3f86"/><stop offset="0.6" stop-color="#121b44"/><stop offset="1" stop-color="#070b1f"/></radialGradient>
<radialGradient id="cream" cx="0.6" cy="0.35" r="0.8"><stop offset="0" stop-color="#fff8ee"/><stop offset="0.7" stop-color="#f6d9c2"/><stop offset="1" stop-color="#e9b79b"/></radialGradient>
</defs>
<g clip-path="url(#tile)"><rect width="1024" height="1024" fill="{bg}"/>{body}
<rect width="1024" height="1024" filter="url(#grain)" opacity="0.18"/></g></svg>'''


VARIANTS = {
    # A: halo on deep navy (reference 1)
    "a_halo": svg(f'''
<circle cx="560" cy="430" r="300" fill="none" stroke="#ffffff" stroke-width="26" opacity="0.9" filter="url(#glow)" stroke-dasharray="1350 600" transform="rotate(-120 560 430)"/>
<circle cx="560" cy="430" r="300" fill="none" stroke="#bcd0ff" stroke-width="70" opacity="0.18" filter="url(#softglow)"/>
{drips(3, 26, "#d7e2ff", 0.4)}
<path d="{RIBBON}" fill="url(#gold)" filter="url(#rough)"/>
<path d="{STRANDS[0]}" fill="#ffffff" opacity="0.55" filter="url(#rough)"/>
<path d="{STRANDS[1]}" fill="#ffe2a8" opacity="0.45" filter="url(#rough)"/>
<path d="{RIBBON}" fill="#fff4d6" opacity="0.35" filter="url(#softglow)"/>
{flecks(11, 46, ["#d0263a", "#8a3bd1", "#ff5a7a", "#ffd27a"])}''', "url(#navy)"),
    # B: blazing gold stroke on black (reference 3)
    "b_ember": svg(f'''
<path d="M 120 300 H 904 M 120 724 H 904" stroke="#3a3a46" stroke-width="3"/>
<path d="{RIBBON}" fill="#ff9a2a" opacity="0.55" filter="url(#softglow)"/>
<path d="{RIBBON}" fill="url(#gold)" filter="url(#rough)"/>
<path d="M 300 740 C 440 580, 600 430, 790 258" fill="none" stroke="#ffffff" stroke-width="22" stroke-linecap="round" filter="url(#glow)"/>
{sparks(5, 70, ["#ffd27a", "#ff9a2a", "#ffffff"])}''', "#06060a"),
    # C: crimson strokes and a light slash on warm cream (reference 2)
    "c_canvas": svg(f'''
{''.join(f'<path d="M {x} 160 L {x - 260} 900" stroke="#c98d72" stroke-width="2" opacity="0.35"/>' for x in range(260, 1160, 46))}
<path d="{STRANDS[1]}" fill="url(#crimson)" opacity="0.85" filter="url(#rough)"/>
<path d="{RIBBON}" fill="url(#crimson)" filter="url(#rough)"/>
<path d="{STRANDS[0]}" fill="#7a1530" opacity="0.6" filter="url(#rough)"/>
<path d="M 160 660 L 880 300" stroke="#ffffff" stroke-width="22" stroke-linecap="round" opacity="0.9" filter="url(#glow)"/>
{flecks(21, 34, ["#d0263a", "#8a3bd1", "#5a0f24"])}''', "url(#cream)"),
}

for name, s in VARIANTS.items():
    (OUT / f"{name}.html").write_text(f'<!DOCTYPE html><html><body style="margin:0;background:transparent">{s}</body></html>')
    print("wrote", OUT / f"{name}.html")
