"""Rough cut of the bed scene in front of the fridge film, from two stills and stand-in lines. For judging the story and timing only.
Needs ffmpeg and numpy.
Usage, from this folder: python build-bed.py <temp folder> <output.mp4> full|short
full:  the bed, then all of cut 9.   short: the bed replaces the night list, so "Eggs" and "Butter" go too."""
import subprocess, sys, numpy as np
TMP, OUT, MODE = sys.argv[1:4]; SR, FPS = 48000, 24
CUT, SAID = "out/cut9-shuts.mp4", "out/voice-gacrux-r1.mp4"
BED, REACH = "assets/still-bed-a.jpg", "assets/still-bed-reach-a.jpg"
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def load(src): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                                               capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
part = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def speech(x): e = np.abs(x).max(1); return np.sqrt((x[e > .15 * e.max()] ** 2).mean())
def trimmed(x): on = np.where(np.abs(x).max(1) > .03 * np.abs(x).max())[0]; return x[on[0]:on[-1] + 1]
def low(x, f0): F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)[:, None]; return np.fft.irfft(F / np.sqrt(1 + (f / f0) ** 4), len(x), axis=0)

film = load(CUT); his = speech(part(film, 15.39, 16.3)); hers = his * .066 / .085       # the loudness of the two voices in cut 9
lines = {n: trimmed(load(f"assets/bed-{n}.wav")) for n in ("chased", "that", "out", "what")}
# when each thing happens in the bed scene, in seconds
ON, LAMP = .9, 1.6                                       # lamp on; length of the dark after it goes off
T = {"chased": 3.0}; end = lambda n: T[n] + len(lines[n]) / SR
T["that"] = end("chased") + 1.8; ELSE = end("that") + 1.1; T["out"] = ELSE + .78 + 1.5; T["what"] = end("out") + 1.5
OFF = end("what") - .03; GRAB = T["what"] + .25
OFF = round(OFF * FPS) / FPS; GRAB = round(GRAB * FPS) / FPS; ON = round(ON * FPS) / FPS

# parts of cut 9: whole, or without the night, "Eggs" and "Butter"
KEEP = [(1.2, 32.08)] if MODE == "full" else [(10.625, 11.333), (12.917, 25.333), (26.917, 32.08)]
start = OFF + LAMP; start = round(start * FPS) / FPS
n = lambda s: str(round(s * FPS))
pic = "scale=1280:720:flags=lanczos:out_range=tv,setsar=1,format=yuv420p"
fc = [f"color=black:s=1280x720:r={FPS},trim=end_frame={n(ON)},setsar=1,format=yuv420p[a]",
      f"[0:v]{pic},trim=end_frame={n(GRAB - ON + .25)},setpts=PTS-STARTPTS[b0]", f"[1:v]{pic},trim=end_frame={n(OFF - GRAB)},setpts=PTS-STARTPTS[b1]",
      f"[b0][b1]xfade=duration=0.25:offset={GRAB - ON:.4f}[b]", f"color=black:s=1280x720:r={FPS},trim=end_frame={n(start - OFF)},setsar=1,format=yuv420p[c]"]
for i, (a, b) in enumerate(KEEP): fc.append(f"[2:v]trim=start={a - .001}:end={b},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[k{i}]")
fc.append("[a][b][c]" + "".join(f"[k{i}]" for i in range(len(KEEP))) + f"concat=n={3 + len(KEEP)}:v=1,fps={FPS}[v]")
ff("-loop", "1", "-r", str(FPS), "-i", BED, "-loop", "1", "-r", str(FPS), "-i", REACH, "-i", CUT, "-filter_complex", ";".join(fc), "-map", "[v]",
   "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", f"{TMP}/bed.mp4")

X = .03; pieces = [part(film, a, b + X) for a, b in KEEP]; total = start + sum(b - a for a, b in KEEP)
mix = np.zeros((int(total * SR) + 2 * SR, 2))
def put(x, s, g=1.0): i = int(s * SR); mix[i:i + len(x)] += x * g
s = start
for (a, b), x in zip(KEEP, pieces): put(fade(x, X, X), s); s += b - a
# the fridge is heard faintly from the next room, and comes closer in the dark
hum = low(part(film, .1, 1.1), 260); L = int((start + X) * SR); bed = np.zeros((L, 2)); k = len(hum); h = int(.3 * SR); w = fade(hum, .3, .3); i = 0
while i < L: m = min(k, L - i); bed[i:i + m] += w[:m]; i += k - h
g = np.interp(np.arange(L) / SR, [0, .3, OFF + .3, start + X], [0, .35, .35, 1])[:, None]; put(fade(bed * g, .01, X), 0)
rng = np.random.default_rng(4)
def click(at, g):                                        # a lamp switch, made in code as a stand-in
    for d, a, f in ((0, 1, 2600), (.035, .6, 1700)):
        t = np.arange(int(.03 * SR)) / SR; y = (np.sin(2 * np.pi * f * t) * .5 + rng.normal(size=len(t)) * .5) * np.exp(-t * 260); put(np.stack([y, y], 1) * a, at + d, g)
click(ON - .035, .14); click(OFF - .035, .2)
for name, x in lines.items(): put(fade(x * his / speech(x), .005, .01 if name == "what" else .04), T[name])
x = fade(part(load(SAID), 4.88, 5.66), .03, .08); put(x * hers / speech(x), ELSE)
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); mix.astype(np.float32).tofile(f"{TMP}/bed.f32")
ff("-i", f"{TMP}/bed.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/bed.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print("lamp on", ON, {k: round(v, 2) for k, v in T.items()}, "what else", round(ELSE, 2), "reach", GRAB, "lamp off", OFF, "fridge", start, "total", round(total, 2))
