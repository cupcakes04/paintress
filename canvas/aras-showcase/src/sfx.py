"""Synthesised sound for aras-showcase: every sound is generated here (no samples, no licences).
Event times are film time and must match src/timeline.js.

    uv run --with numpy python src/sfx.py        → assets/audio/aras_sfx.wav
"""
import wave
from pathlib import Path
import numpy as np

SR = 48000
DUR = 31.0
N = int(SR * DUR)
mix = np.zeros(N)
rng = np.random.default_rng(7)


def t_axis(d):
    return np.arange(int(SR * d)) / SR


def env(d, a=0.005, r=None):
    """attack then exponential decay over d seconds"""
    t = t_axis(d)
    r = r or d / 4
    return np.minimum(t / a, 1.0) * np.exp(-t / r)


def put(sig, at, gain=1.0):
    i = int(at * SR)
    j = min(N, i + len(sig))
    if i < N:
        mix[i:j] += gain * sig[: j - i]


def sine(f, d):
    return np.sin(2 * np.pi * f * t_axis(d))


def square(f, d, harmonics=7):   # band-limited square: soft, "computer" beep
    t = t_axis(d)
    return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 2 * harmonics, 2)) * (4 / np.pi)


def noise(d):
    return rng.standard_normal(int(SR * d))


def lowpass(x, cutoff):          # one-pole
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def thump(f=55, d=0.5, drop=0.5):  # pitch-dropping kick
    t = t_axis(d)
    ph = 2 * np.pi * np.cumsum(f * (1 + drop * np.exp(-t / 0.04))) / SR
    return np.sin(ph) * env(d, 0.002, d / 5)


def click(d=0.03, f=2200):
    return (sine(f, d) + 0.5 * noise(d)) * env(d, 0.0005, 0.006)


# ---- bed: low pad, the "machine" breathing under everything ----
t = t_axis(DUR)
pad = sum(np.sin(2 * np.pi * f * t + p) * g for f, p, g in [(55, 0, 1), (55.4, 1.3, 0.8), (82.4, 0.4, 0.5), (110.3, 2.1, 0.25)])
shape = np.interp(t, [0, 1.5, 14.8, 15.0, 18.9, 19.0, 22.6, 23.2, 27.4, 28.1, 31],
                     [0, 1, 1, 0.55, 0.55, 0.25, 0.25, 1, 0.8, 0.5, 0])
trem = 1 - 0.35 * (np.sin(2 * np.pi * 0.7 * t) * ((t > 19) & (t < 22.6)))     # time-stop shimmer
mix += 0.13 * pad * shape * trem

# ---- hook: scan sweep (0.15–2.6) ----
d = 2.6
sweep_f = np.linspace(200, 1800, int(SR * d))
sw = np.sin(2 * np.pi * np.cumsum(sweep_f) / SR) * 0.25 + lowpass(noise(d), 1800) * 0.6
put(sw * np.interp(t_axis(d), [0, 0.3, 2.2, 2.6], [0, 1, 0.6, 0]), 0.15, 0.6)
put(click(0.04, 1600), 2.62, 0.7)                       # scan lands

# ---- hardware callouts (8.5, 9.3, 10.1, 10.9): small ticks as each lock appears ----
for k, at in enumerate([8.5, 9.3, 10.1, 10.9]):
    put(square(660 + 110 * k, 0.07) * env(0.07, 0.002, 0.02), at, 0.4)
    put(click(0.02, 3000), at + 0.3, 0.5)

# ---- trouble: brake lights, FCW warning, lock-on ----
put(thump(70, 0.3, 0.3), 13.5, 0.25)
for k in range(4):                                      # two-tone forward-collision warning
    put(square(1000 if k % 2 == 0 else 1250, 0.09) * env(0.09, 0.003, 0.05), 14.0 + 0.2 * k, 0.22)
put(lowpass(noise(0.25), 4000) * np.linspace(0, 1, int(SR * 0.25)) ** 2, 13.65, 0.3)   # lock-on fly-in
put(click(0.03, 2400), 14.13, 0.6)                      # bracket bites (overshoot settle)

# ---- the vote ----
put(thump(48, 0.7, 0.6), 15.0, 0.5)                     # hard cut to the screen
put(click(0.03, 1200), 15.0, 0.5)
for f, at in [(880, 15.6), (988, 16.6), (1175, 17.6)]:  # each mind agrees, rising
    put(square(f, 0.16) * env(0.16, 0.003, 0.07), at, 0.28)
    put(thump(120, 0.12, 0.2), at, 0.35)
chord = sum(square(f, 0.5) for f in (587, 740, 880)) / 3   # verdict stamp
put(chord * env(0.5, 0.002, 0.15), 18.3, 0.35)
put(thump(45, 0.8, 0.8), 18.3, 0.5)

# ---- freeze: time stops ----
ring = sum(sine(f, 2.5) * g for f, g in [(2637, 1), (3951, 0.4)]) * env(2.5, 0.002, 0.7)
put(ring, 19.0, 0.12)
put(thump(40, 0.6, 0.3), 19.0, 0.5)

# ---- resume → brake ----
d = 0.6
rise = np.sin(2 * np.pi * np.cumsum(np.linspace(90, 420, int(SR * d))) / SR) * np.linspace(0, 1, int(SR * d)) ** 2
put(rise, 22.4, 0.35)
put(thump(52, 0.9, 0.7), 23.0, 0.6)                     # actuator fires
put(lowpass(noise(0.05), 6000) * env(0.05, 0.001, 0.01), 23.0, 0.6)   # mechanical clack
for k in range(7):                                      # haptic buzz, every 0.35 s (matches the rings)
    b = square(75, 0.13, 4) * env(0.13, 0.004, 0.06)
    put(b, 22.8 + 0.35 * k, 0.3)
put(lowpass(noise(1.6), 900) * np.interp(t_axis(1.6), [0, 0.2, 1.6], [0, 1, 0]), 23.0, 0.25)  # tyre scrub

# ---- resolve + title ----
for f in (523, 659, 784):                               # ALL CLEAR: soft triad
    put(sine(f, 1.4) * env(1.4, 0.02, 0.5), 27.4, 0.08)
put(thump(36, 1.4, 0.9), 28.1, 0.55)
put(ring * 0.8, 28.1, 0.1)

# ---- simple room: two feedback delays, then normalise ----
out = mix.copy()
for delay, g in [(0.057, 0.35), (0.083, 0.28)]:
    k = int(delay * SR)
    for _ in range(4):
        out[k:] += g * out[:-k]
        g *= 0.5
out = out / (np.max(np.abs(out)) + 1e-9) * 0.89            # about -1 dBFS
fade = np.ones(N); fade[-int(0.3 * SR):] = np.linspace(1, 0, int(0.3 * SR))
out *= fade

dst = Path(__file__).resolve().parent.parent / "assets" / "audio" / "aras_sfx.wav"
dst.parent.mkdir(parents=True, exist_ok=True)
pcm = (np.clip(out, -1, 1) * 32767).astype("<i2")
stereo = np.column_stack([pcm, pcm]).ravel()
with wave.open(str(dst), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(stereo.tobytes())
print("wrote", dst, f"{DUR:.1f} s")
