"""Rough cut of "the day off": a new night made from the approved footage, with stand-in lines, then cut 9 without "Eggs" and "Butter".
For judging the words and the timing only: his lips don't match at night. Needs ffmpeg and numpy.
Usage, from this folder: python build-dayoff.py <temp folder> <output.mp4>"""
import subprocess, sys, numpy as np
TMP, OUT = sys.argv[1:3]; SR, FPS, W, H = 48000, 24, 1280, 720
CUT, SAID = "out/cut9-shuts.mp4", "out/voice-gacrux-r1.mp4"
def ff(*a, **k): return subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, **k)
def load(src): return np.frombuffer(ff("-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-", capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
part = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def speech(x): e = np.abs(x).max(1); return np.sqrt((x[e > .15 * e.max()] ** 2).mean())
def trimmed(x): on = np.where(np.abs(x).max(1) > .03 * np.abs(x).max())[0]; return x[on[0]:on[-1] + 1]
# picture: frames of cut 9. He says his first word, then a quiet stretch runs back and forth while he thinks and talks, then he shuts the door
f = lambda s: round(s * FPS); A, B = f(5.17), f(6.29); there, back = list(range(A, B)), list(range(B - 1, A - 1, -1))
night = list(range(0, B)) + (back + there) * 2 + list(range(f(7.25), 224))      # 224: the first black frame after he shuts the door
rest = list(range(224, f(11.333))) + list(range(f(12.917), f(25.333))) + list(range(f(26.917), 770))
raw = np.frombuffer(ff("-i", CUT, "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-", capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", f"{TMP}/day.mp4"], stdin=subprocess.PIPE)
seq = night + rest; prev = None; blend = 0
for i, k in enumerate(seq):
    x = raw[min(k, len(raw) - 1)]
    if i and abs(k - seq[i - 1]) > 1: prev, blend = raw[seq[i - 1]].astype(np.float32), 5
    if blend: m = 1 - blend / 6; x = (prev * (1 - m) + x * m).astype(np.uint8); blend -= 1
    enc.stdin.write(x.tobytes())
enc.stdin.close(); assert enc.wait() == 0
D = len(night) / FPS; total = len(seq) / FPS
# sound
film = load(CUT); his = speech(part(film, 15.39, 16.3)); hers = his * .066 / .085; mix = np.zeros((int(total * SR) + 2 * SR, 2))
def put(x, s, g=1.0): i = int(s * SR); mix[i:i + len(x)] += x * g; return round(s + len(x) / SR, 2)
hum = part(film, .1, 1.1); X = .03; s = 0.0
while s < D: put(fade(hum, .2, .2)[:int((D + X - s) * SR)], s); s += .8
s = D
for a, b in ((224 / FPS, 11.333), (12.917, 25.333), (26.917, 32.08)): put(fade(part(film, a, b + X), X, X), s); s += f(b) / FPS - f(a) / FPS
eggs = fade(part(film, 11.6, 12.3), .05, .08); log = {"eggs": (4.4, put(eggs, 4.4))}
x = fade(part(load(SAID), 4.88, 5.66), .03, .08); log["what else"] = (5.95, put(x * hers / speech(x), 5.95))
off, tired = trimmed(load("assets/day-off.wav")), trimmed(load("assets/day-tired.wav"))
t = D - len(off) / SR + .02; log["day off"] = (round(t, 2), put(fade(off * his / speech(off), .005, .015), t))
t -= .8 + len(tired) / SR; log["tired"] = (round(t, 2), put(fade(tired * his / speech(tired), .005, .04), t))
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); mix.astype(np.float32).tofile(f"{TMP}/day.f32")
ff("-i", f"{TMP}/day.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/day.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print("dark", round(D, 2), log, "total", round(total, 2))
