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

# merged B + C (the user liked both): crimson paint under a blazing gold stroke of light
GOLD = "M 262 786 C 410 606, 590 418, 838 214 C 752 360, 590 560, 340 800 Z"
CRIMSON_BG = """<radialGradient id="oxblood" cx="0.55" cy="0.45" r="0.8"><stop offset="0" stop-color="#4a0d1c"/><stop offset="0.55" stop-color="#1c0509"/><stop offset="1" stop-color="#050204"/></radialGradient>
<radialGradient id="litcanvas" cx="0.42" cy="0.38" r="0.85"><stop offset="0" stop-color="#fff6e6"/><stop offset="0.55" stop-color="#f1cfb2"/><stop offset="1" stop-color="#9a5a44"/></radialGradient>"""


def merged(bg, hatch, hatch_op, ember_cols, fleck_cols, glow_col, glow_op):
    return svg(f"""
{''.join(f'<path d="M {x} 150 L {x - 260} 900" stroke="{hatch}" stroke-width="2" opacity="{hatch_op}"/>' for x in range(260, 1160, 46))}
<g transform="translate(-58 58)">
  <path d="{STRANDS[1]}" fill="url(#crimson)" opacity="0.8" filter="url(#rough)"/>
  <path d="{RIBBON}" fill="url(#crimson)" filter="url(#rough)"/>
  <path d="{STRANDS[0]}" fill="#6a1028" opacity="0.65" filter="url(#rough)"/>
</g>
<path d="{GOLD}" fill="{glow_col}" opacity="{glow_op}" filter="url(#softglow)"/>
<path d="{GOLD}" fill="url(#gold)" filter="url(#rough)"/>
<path d="M 318 760 C 460 600, 620 450, 812 250" fill="none" stroke="#ffffff" stroke-width="20" stroke-linecap="round" filter="url(#glow)"/>
{sparks(5, 64, ember_cols)}
{flecks(21, 30, fleck_cols)}""", bg).replace("<defs>", "<defs>" + CRIMSON_BG, 1)


VARIANTS["d_merged_dark"] = merged("url(#oxblood)", "#7a3a2a", 0.22, ["#ffd27a", "#ff9a2a", "#ffffff", "#ff5a4a"], ["#d0263a", "#8a3bd1", "#ffb35a"], "#ff9a2a", 0.55)
VARIANTS["e_merged_lit"] = merged("url(#litcanvas)", "#b97a5e", 0.35, ["#e0701a", "#c0301e", "#ffffff", "#ffb020"], ["#d0263a", "#8a3bd1", "#5a0f24"], "#ffb347", 0.45)

# F: black + gold stroke (high contrast) with crimson petals peeling off and drifting (user's direction)
PETAL_DEFS = """<radialGradient id="petal" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stop-color="#ff6a6a"/><stop offset="0.45" stop-color="#d0263a"/><stop offset="1" stop-color="#5a0f24"/></radialGradient>
<radialGradient id="night" cx="0.5" cy="0.48" r="0.75"><stop offset="0" stop-color="#1a1410"/><stop offset="0.6" stop-color="#0a0807"/><stop offset="1" stop-color="#020202"/></radialGradient>"""


def petals(seed, n, scale=(0.7, 1.6), spread=110, drift=(60, 240)):
    """petals born along the stroke, drifting up-right and outward, curled and turning"""
    r = random.Random(seed); out = []
    for _ in range(n):
        u = r.random() ** 0.8                                  # more near the lower end, where the stroke began
        bx, by = 262 + (838 - 262) * u, 786 + (214 - 786) * u
        d = r.uniform(*drift); ang = r.uniform(-75, 45)          # drift away into the open space (right and down-right)
        import math
        x = bx + d * math.cos(math.radians(ang)) + r.gauss(0, spread / 3)
        y = by - d * math.sin(math.radians(ang)) * 0.6 + r.gauss(0, spread / 3)
        x = min(max(x, 190), 834); y = min(max(y, 190), 834)       # keep inside a safe margin
        k = r.uniform(*scale); rot = r.uniform(0, 360); curl = r.uniform(-6, 6)
        out.append(f'<path d="M 0 -22 C {12 + curl} -12, {11 + curl} 12, 0 22 C {-9 + curl} 10, {-11 + curl} -12, 0 -22 Z" '
                   f'fill="url(#petal)" opacity="{r.uniform(0.7, 1):.2f}" transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({k:.2f} {k * r.uniform(0.55, 0.9):.2f})"/>')
    return "\n".join(out)


def gold_petals(seed, n, big):
    return svg(f"""
<path d="{GOLD}" fill="#ff9a2a" opacity="0.6" filter="url(#softglow)"/>
<path d="{GOLD}" fill="url(#gold)" filter="url(#rough)"/>
<path d="M 318 760 C 460 600, 620 450, 812 250" fill="none" stroke="#ffffff" stroke-width="20" stroke-linecap="round" filter="url(#glow)"/>
{sparks(5, 34, ["#ffd27a", "#ff9a2a", "#ffffff"])}
{petals(seed, n, (1.9, 3.4) if big else (1.0, 2.0), 90 if big else 120, (120, 330) if big else (60, 280))}""", "url(#night)").replace("<defs>", "<defs>" + PETAL_DEFS, 1)


VARIANTS["f_petals_trail"] = gold_petals(31, 30, False)
VARIANTS["g_petals_bold"] = gold_petals(44, 9, True)

# H/I: wider gold pen on black, red "flow" streaks (tapered, curved slivers carried away
# by a flow; not shapes). User direction: high contrast like the black-gold reference.
import math
WIDE = "M 214 812 C 380 600, 580 392, 866 186 C 790 360, 610 610, 340 866 Z"
FLOW_DEFS = """<filter id="blur2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>
<radialGradient id="night2" cx="0.5" cy="0.48" r="0.75"><stop offset="0" stop-color="#17110d"/><stop offset="0.6" stop-color="#080605"/><stop offset="1" stop-color="#010101"/></radialGradient>"""


def streak(x0, y0, ang, L, bend, wmax, color, op, blur):
    """one tapered sliver along a quadratic curve; width ~ sin(pi t)^0.6 (thin ends)"""
    dx, dy = math.cos(ang), -math.sin(ang)
    x2, y2 = x0 + dx * L, y0 + dy * L
    cx, cy = (x0 + x2) / 2 - dy * bend, (y0 + y2) / 2 + dx * bend       # control point off the chord
    left, right = [], []
    for i in range(13):
        t = i / 12
        px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x2
        py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y2
        tx = 2 * (1 - t) * (cx - x0) + 2 * t * (x2 - cx); ty = 2 * (1 - t) * (cy - y0) + 2 * t * (y2 - cy)
        n = math.hypot(tx, ty) or 1; nx, ny = -ty / n, tx / n
        w = wmax * (math.sin(math.pi * t) ** 0.6) * (1 - 0.35 * t)           # heavier at the head
        left.append((px + nx * w, py + ny * w)); right.append((px - nx * w, py - ny * w))
    pts = left + right[::-1]
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    return f'<path d="{d}" fill="{color}" opacity="{op:.2f}"{" filter=\"url(#blur2)\"" if blur else ""}/>'


def flow(seed, n, Lr, wr, bendr, off=(50, 230)):
    """streaks start beside the pen (lower-right side, in the dark) and flow along it while peeling away"""
    r = random.Random(seed); out = []
    reds = ["#e0283c", "#c0182e", "#ff4a3a", "#8e0f22", "#ff6a4a"]
    sx, sy = 866 - 214, 186 - 812; m = math.hypot(sx, sy); sx, sy = sx / m, sy / m   # along the pen (screen coords)
    nx, ny = -sy, sx                                                                 # normal → lower-right
    for _ in range(n):
        u = r.uniform(0.08, 0.95)
        bx, by = 214 + (866 - 214) * u, 812 + (186 - 812) * u
        o = r.uniform(*off) * (1 if r.random() < 0.85 else -0.5)                     # most on the dark side
        x0, y0 = bx + nx * o, by + ny * o
        a = math.radians(r.uniform(5, 55))                                           # peel away from the pen
        dx, dy = sx * math.cos(a) + nx * math.sin(a), sy * math.cos(a) + ny * math.sin(a)
        ang = math.atan2(-dy, dx)
        L = r.uniform(*Lr); bend = r.uniform(*bendr) * r.choice([1, 1, -1])
        if not (150 < x0 < 874 and 150 < y0 < 874): continue
        out.append(streak(x0, y0, ang, L, bend, r.uniform(*wr), r.choice(reds), r.uniform(0.7, 1.0), r.random() < 0.25))
    return "\n".join(out)


def gold_flow(seed, n, Lr, wr, bendr):
    return svg(f"""
<path d="{WIDE}" fill="#ff9a2a" opacity="0.6" filter="url(#softglow)"/>
<path d="{WIDE}" fill="url(#gold)" filter="url(#rough)"/>
<path d="M 300 790 C 460 610, 630 440, 840 226" fill="none" stroke="#ffffff" stroke-width="30" stroke-linecap="round" filter="url(#glow)"/>
{sparks(5, 26, ["#ffd27a", "#ff9a2a", "#ffffff"])}
{flow(seed, n, Lr, wr, bendr)}""", "url(#night2)").replace("<defs>", "<defs>" + FLOW_DEFS, 1)


VARIANTS["h_flow_fine"] = gold_flow(7, 52, (30, 120), (2.5, 6), (8, 36))
VARIANTS["i_flow_bold"] = gold_flow(12, 24, (70, 200), (5, 11), (20, 70))

# J/K: red STRIPES (long flowing ribbons in the pen's wake) over a cold background taken from
# reference 1's atmosphere (navy glow + white halo arc). The character itself is never drawn.
HALO_DEFS = """<radialGradient id="coldglow" cx="0.36" cy="0.34" r="0.62"><stop offset="0" stop-color="#26376e"/><stop offset="0.5" stop-color="#0f1630"/><stop offset="1" stop-color="#040508"/></radialGradient>"""


def stripes(seed, n, width, spread, lift):
    """parallel-ish ribbons following the pen, offset to its lower-right, curling away at the top"""
    r = random.Random(seed); out = []
    reds = ["#e0283c", "#c0182e", "#ff4a3a", "#a3122a"]
    sx, sy = 866 - 214, 186 - 812; m = math.hypot(sx, sy); sx, sy = sx / m, sy / m
    nx, ny = -sy, sx
    for i in range(n):
        o = 105 + i * spread + r.uniform(-6, 6)                     # stacked just outside the pen's edge
        u0, u1 = r.uniform(0.02, 0.25), r.uniform(0.75, 0.98)
        L = (u1 - u0) * math.hypot(866 - 214, 186 - 812)
        x0 = 214 + (866 - 214) * u0 + nx * o; y0 = 812 + (186 - 812) * u0 + ny * o
        a = math.radians(r.uniform(-4, 6))
        dx, dy = sx * math.cos(a) + nx * math.sin(a), sy * math.cos(a) + ny * math.sin(a)
        out.append(streak(x0, y0, math.atan2(-dy, dx), L, lift * (1 + 0.3 * i), width * r.uniform(0.75, 1.1),
                          reds[i % len(reds)], r.uniform(0.75, 0.95), i == n - 1))
    return "\n".join(out)


def halo_stripes(seed, n, width, spread, lift):
    return svg(f"""
<circle cx="390" cy="360" r="300" fill="none" stroke="#dfe8ff" stroke-width="18" opacity="0.55" filter="url(#glow)" stroke-dasharray="1300 700" transform="rotate(150 390 360)"/>
<circle cx="390" cy="360" r="300" fill="none" stroke="#9fb6ff" stroke-width="60" opacity="0.12" filter="url(#softglow)"/>
{drips(3, 14, "#c9d6ff", 0.22)}
{stripes(seed, n, width, spread, lift)}
<path d="{WIDE}" fill="#ff9a2a" opacity="0.6" filter="url(#softglow)"/>
<path d="{WIDE}" fill="url(#gold)" filter="url(#rough)"/>
<path d="M 300 790 C 460 610, 630 440, 840 226" fill="none" stroke="#ffffff" stroke-width="30" stroke-linecap="round" filter="url(#glow)"/>
{sparks(5, 22, ["#ffd27a", "#ff9a2a", "#ffffff"])}""", "url(#coldglow)").replace("<defs>", "<defs>" + FLOW_DEFS + HALO_DEFS, 1)


VARIANTS["j_halo_stripes"] = halo_stripes(3, 5, 12, 30, 30)
VARIANTS["k_halo_ribbons"] = halo_stripes(8, 3, 20, 44, -40)

for name, s in VARIANTS.items():
    (OUT / f"{name}.html").write_text(f'<!DOCTYPE html><html><body style="margin:0;background:transparent">{s}</body></html>')
    print("wrote", OUT / f"{name}.html")
