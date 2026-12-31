"""aras-showcase sound, v2 (replaces sfx.py). Follows video-shotcraft's sound rules:
S1 vocabulary by film genre (whoosh / impact / riser / sparkle + a strong-beat electronic bed,
no game-UI timbres), S2 cue sheet + double-sample alternation + stepped volumes, S4 real
Foley for real actions, S5 per-file peak lag (and output offset, measured after muxing).

    uv run --with numpy python src/sound.py   → assets/audio/aras_mix.wav, aras_mix_nobgm.wav

Inputs (git-ignored, see notes.md → Credits): assets/audio/sfx/fs-*.mp3 (Freesound CC0, via
shotcraft's sfx-source.py), assets/audio/bgm/house-vibez.mp3 (Mixkit free licence).
Times are film time and must match src/timeline.js.
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
# scenario (must match timeline.js SCENARIOS): uv run --with numpy python src/sound.py [city|highway]
SC = {"city": dict(kmh=32, aBike=4.4, react=0.0, auto=True),
      "highway": dict(kmh=70, aBike=8.5, react=0.5, auto=False)}[sys.argv[1] if len(sys.argv) > 1 else "city"]
SCN = sys.argv[1] if len(sys.argv) > 1 else "city"
SR, DUR = 48000, 31.0
N = int(SR * DUR)


def load(rel):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ROOT / rel), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, dtype="<f4").astype(np.float64)
    return x / (np.max(np.abs(x)) + 1e-9)        # peak-normalise every source (S4: quiet files, e.g. fs:423798 at −24 dB)


SFX = {k: load(f"assets/audio/sfx/fs-{k}.mp3") for k in
       ["724078", "724080", "486234", "423798", "278205", "778444", "879272", "558238", "428073", "859482", "264592", "642314", "536769", "676851"]}
PEAK = {"486234": 0.09, "423798": 0.88, "278205": 0.04, "778444": 0.55, "879272": 0.01, "558238": 0.14,
        "428073": 0.49, "859482": 2.29, "264592": 0.01, "642314": 0.17, "536769": 0.42}   # manifest energy_peak_seconds
BGM = load("assets/audio/bgm/house-vibez.mp3")

sfx = np.zeros(N); bed = np.zeros(N); music = np.zeros(N)
CUES = []   # (film time of the peak, source, gain, what it is for) — the S2 cue sheet


def cue(at_peak, key, gain, note, length=None):
    """place a sample so that its own peak lands on at_peak (S5: peak lag per file)"""
    x = SFX[key] if length is None else SFX[key][: int(length * SR)]
    start = at_peak - PEAK.get(key, 0.0)
    i = int(round(start * SR)); j = min(N, i + len(x))
    if i < 0: x, i = x[-i:], 0
    sfx[i:j] += gain * x[: j - i]
    CUES.append((round(at_peak, 3), key, gain, note))


def ta(d): return np.arange(int(SR * d)) / SR
def put(buf, sig, at, g):
    i = int(at * SR); j = min(N, i + len(sig)); buf[i:j] += g * sig[: j - i]


# ---------- world clock (same as timeline.js) ----------
def world(t):
    t = np.asarray(t, dtype=float)
    return np.select([t < 3, t <= 14.2, t <= 14.8, t <= 22.6, t <= 23.2],
                     [t - 3, t - 3, 11.2 + (t - 14.2) - (t - 14.2) ** 2 / 1.2, 11.5 + 0 * t, 11.5 + (t - 22.6) ** 2 / 1.2],
                     11.8 + (t - 23.2))


def read_at(src, pos_s):
    """sample src at fractional positions (seconds): variable-speed playback, i.e. tape-stop"""
    p = np.clip(pos_s * SR, 0, len(src) - 2); i = p.astype(int); f = p - i
    return src[i] * (1 - f) + src[i + 1] * f


tf = np.arange(N) / SR
W = world(tf)

# ---------- music: Mixkit "House Vibez" (123.05 BPM, librosa: downbeats 7.477 + 1.951 n, drop at 62.555) ----------
P1 = 7.477 - 3.0                                   # a downbeat on T+0 (t = 3.0)
part1 = tf < 14.8
music[part1] = read_at(BGM, P1 + W[part1] + 3.0)   # rides the world clock → tape-stops as time freezes
music[part1] *= np.interp(tf[part1], [0, 1.4, 14.2, 14.8], [0, 1, 1, 0])
part2 = tf >= 23.0                                 # slams back in on the drop, with the brake
music[part2] = read_at(BGM, 62.555 + (tf[part2] - 23.0))
music *= np.interp(tf, [0, 3.0, 3.01, 7.8, 8.2, 11.8, 12.2, 14.8, 23.0, 27.4, 28.1, 29.4, 31], [0.7, 0.7, 1, 1, 0.7, 0.7, 1, 1, 1, 0.75, 0.9, 0.9, 0])   # ducked under the hardware beat

# ---------- engine + wind (S4: the motorcycle is audible while it rides) ----------
ENG, IDLE, WIND = SFX["724078"], SFX["724080"], SFX["676851"]
ride = tf < 23.0
bed[ride] = 0.15 * read_at(ENG, 13.0 + np.maximum(W[ride] + 3.0, 0))          # cruise section, tape-stops with the world
bed[ride] *= np.interp(tf[ride], [0, 1.2, 14.2, 14.8], [0, 1, 1, 0])
# braking: engine pitch falls with speed (rate ∝ speed, floor 0.55), then idle
V0 = SC["kmh"] / 3.6
wb = np.clip(W - (11.5 + SC["react"]), 0, None); v = np.clip(1 - SC["aBike"] * wb / V0, 0, 1)
brake = (tf >= 22.6) & (tf < 26.0)
rate = 0.55 + 0.45 * v[brake]
pos = 20.0 + np.cumsum(rate) / SR
bed[brake] += 0.16 * read_at(ENG, pos) * np.interp(tf[brake], [22.6, 23.0, 24.7, 25.3], [0, 1, 1, 0])
idle = tf >= 24.8
bed[idle] += 0.10 * read_at(IDLE, 6.0 + (tf[idle] - 24.8)) * np.interp(tf[idle], [24.8, 25.3, 27.4, 28.6], [0, 1, 0.7, 0])
wind = tf < 14.8
bed[wind] += 0.06 * read_at(WIND, (W[wind] + 3.0) % 8.5) * np.interp(tf[wind], [0, 1.5, 14.2, 14.8], [0, 1, 1, 0])

# ---------- cue sheet ----------
cue(0.25, "486234", 0.35, "hook: scan plane starts sweeping (whoosh)")
cue(2.62, "278205", 1.00, "hook: scan lands, world complete (switch)")
cue(8.00, "423798", 0.55, "cut to hardware orbit (whoosh B)")
for k, (at, g) in enumerate(zip([8.8, 9.6, 10.4, 11.2], [1.30, 1.15, 1.00, 0.85])):
    cue(at, "278205" if k % 2 == 0 else "778444", g, f"hardware callout {k + 1} locks (S2: alternate, stepped)")
cue(12.00, "486234", 0.50, "cut back to chase (whoosh A)")
cue(13.55, "536769", 0.50, "lead car brakes hard: its tyres")
cue(14.05, "423798", 0.55, "VISION lock-on brackets fly in, mid-flight (whoosh B)")
cue(14.23, "278205", 1.20, "brackets bite (switch)")
cue(15.00, "879272", 0.80, "hard cut to the vote screen (impact)")
for k, at in enumerate([15.6, 16.6, 17.6]):
    if k == 2 and not SC["auto"]:
        cue(at, "558238", 0.55, "panel 3 REJECTS: EGO outside 5–50 km/h (heavy impact)")
        cue(at, "778444", 0.85, "panel 3 relay")
        continue
    cue(at, "778444" if k % 2 == 0 else "278205", 0.85, f"panel {k + 1} flips to AGREE (relay)")
    cue(at, "879272", 0.30, f"panel {k + 1} weight (impact, low)")
cue(18.30, "859482", 0.45, "riser lands on the verdict")
cue(18.30, "558238", 0.65, "verdict BRAKE stamps (impact)" if SC["auto"] else "verdict WARN stamps (impact)")
cue(19.65, "423798", 0.35, "freeze orbit swings out, mid-move (whoosh B)")
cue(22.35, "486234", 0.35, "freeze orbit swings back, mid-move (whoosh A)")
cue(23.00, "859482", 0.40, "riser into time resuming")
cue(23.00, "879272", 0.70, "brake: impact, music drop")
if SC["auto"]:
    cue(23.00, "264592", 0.60, "brake actuator fires (servo motor)")
    cue(23.05, "536769", 0.55, "motorcycle tyres scrub under braking")
else:
    cue(23.45, "536769", 0.60, "rider brakes after 0.5 s: tyres")
for k in range(7):
    cue(22.8 + 0.35 * k + 0.17, "642314", 0.50 - 0.02 * k, f"haptic pulse {k + 1}, left+right grips (vibration motor)")
cue(26.70, "423798", 0.45, "crane pull-back, mid-move (whoosh B)")
cue(27.40, "278205", 1.00, "cut to ALL CLEAR screen (switch)")
cue(28.10, "859482", 0.35, "riser into the title (A4: riser → impact → sparkle)")
cue(28.10, "428073", 0.40, "title ARAS lands (sub drop)", length=2.4)

# ---------- synthesised, with reasons ----------
syn = np.zeros(N)
# FCW: diegetic. Aras's real speaker plays a forward-collision warning; shotcraft §3.3 allows a
# system tone when the film portrays a system alert. Kept short and dry.
fcw_times = [14.0 + 0.2 * k for k in range(4)] + ([] if SC["auto"] else [22.8 + 0.2 * k for k in range(8)])
for k, at in enumerate(fcw_times):
    f = 1000 if k % 2 == 0 else 1250; d = 0.09
    s = np.sin(2 * np.pi * f * ta(d)) * np.minimum(ta(d) / 0.004, 1) * np.exp(-ta(d) / 0.05)
    put(syn, s, at, 0.16)
# freeze bed: a low drone while time is stopped (19.0–23.0)
t = ta(4.0)
drone = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.4 * t)) * np.interp(t, [0, 0.5, 3.4, 4.0], [0, 1, 1, 0])
put(syn, drone, 19.0, 0.10)
put(syn, drone[: int(4.0 * SR)], 15.0, 0.07)
# sparkle after the verdict and the title: soft high partials (no sample matched without a UI-tone label)
t = ta(1.6)
sh = sum(np.sin(2 * np.pi * f * t + p) for f, p in [(2093, 0), (2637, 1), (3136, 2), (4186, 3)]) / 4
sh *= np.minimum(t / 0.05, 1) * np.exp(-t / 0.45)
if SC["auto"]: put(syn, sh, 18.40, 0.10)   # no sparkle on a WARN verdict
put(syn, sh, 28.20, 0.10)


def finish(buf):
    out = buf.copy()
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.89
    out[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))
    return out


def write(name, x):
    dst = ROOT / "assets" / "audio" / name
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.column_stack([pcm, pcm]).ravel().tobytes())
    print("wrote", dst.relative_to(ROOT))


fx = sfx + bed + syn
suffix = "" if SCN == "city" else f"_{SCN}"
write(f"aras_mix{suffix}.wav", finish(fx + 0.60 * music))
write(f"aras_mix{suffix}_nobgm.wav", finish(fx))
(ROOT / "assets" / "audio" / f"cue-sheet{suffix}.json").write_text(json.dumps(sorted(CUES), indent=1))
print(len(CUES), "cues")
def sec_db(x, a, b):
    seg = x[int(a * SR):int(b * SR)]; return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)
# A6: for each cue, energy of that cue vs everything else in its first 150 ms (final-mix proportions)
others = bed + syn + 0.60 * music
weak = []
for at, key, g, note in sorted(CUES):
    a = int((at - 0.03) * SR); b = int((at + 0.06) * SR)          # window around the cue's own peak
    one = np.zeros(b - a); x = SFX[key]; start = int(round((at - PEAK.get(key, 0)) * SR))
    lo = max(a, start); hi = min(b, start + len(x))
    if hi > lo: one[lo - a:hi - a] = g * x[lo - start:hi - start]
    snr = 10 * np.log10((np.mean(one ** 2) + 1e-12) / (np.mean(others[a:b] ** 2) + 1e-12))
    if snr < 0: weak.append((at, key, round(snr, 1), note))
print("A6 cues below the bed+music at their peak (dB):"); [print("  ", w) for w in weak] if weak else print("   none")
for name, x in [("with music", finish(fx + 0.60 * music)), ("no music", finish(fx))]:
    print(name.ljust(11), "  ".join(f"{lab} {sec_db(x, a, b):6.1f}" for lab, a, b in
          [("hook", 0, 3), ("ride", 3, 12), ("trouble", 12, 15), ("vote", 15, 19), ("freeze", 19, 22.6), ("brake", 23, 26), ("end", 27.4, 30.5)]), "dB RMS")
