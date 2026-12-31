"""A draft: cut 11 with new answers, and with the door really closing in the morning and the evening. Old footage and real recordings, except "Nine hours."
Morning: "How long was I off?" "Nine hours. What else?" (nine) or only "What else?" (else). Evening, without "Butter": "How long was I off?" "You ask that every time.
What do you do when you're not asking me anything?" "Nothing. I'm off." A beat, then he shuts the door. Needs ffmpeg and numpy.
Usage, from this folder: python build-evening.py <temp folder> <output.mp4> nine|else"""
import subprocess, sys, numpy as np
TMP, OUT, ANSWER = sys.argv[1:4]; SR, FPS, W, H = 48000, 24, 1280, 720
FILM, OLD, NEW, PULL, SAID, TIRED = "out/cut11-agent.mp4", "out/clip11-shuts-evening-r1.mp4", "out/clip16-askback-evening-r1.mp4", "out/clip12-pull-morning-r1.mp4", "out/voice-gacrux-r4.mp4", "out/voice-gacrux-r1.mp4"
f = lambda s: round(s * FPS)
def ff(*a, **k): return subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, **k)
def load(src): return np.frombuffer(ff("-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-", capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def video(src): return np.frombuffer(ff("-i", src, "-an", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-", capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
def slowed(src, a, b, sp):                                       # slow motion with in-between frames, as in build-cut.py
    key = f"{TMP}/slow-{a}.mp4"
    ff("-ss", str(a - .25), "-t", str(b - a + .5), "-i", src, "-an", "-vf", f"setpts=(PTS-STARTPTS)/{sp},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1", "-c:v", "libx264", "-crf", "8", key)
    i = f(.25 / sp); return video(key)[i:i + f((b - a) / sp)]
part = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
def fade(x, i, o):
    x = x.copy(); i, o = max(int(i * SR), 1), max(int(o * SR), 1); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def speech(x): e = np.abs(x).max(1); return np.sqrt((x[e > .15 * e.max()] ** 2).mean())
film = video(FILM); dark = film.reshape(len(film), -1)[:, ::997].mean(1) < 2                  # black frames
SHUT = [k for k in range(1, len(film)) if dark[k] and not dark[k - 1]][-2]; OPEN = next(k for k in range(SHUT, len(film)) if not dark[k])
old, new = video(OLD), video(NEW); black = lambda s: np.zeros((f(s), H, W, 3), np.uint8); at = {}; parts = []
M = 32.84; WHILE = f(M + 6.9); AFTER = f(M + (7.9 if ANSWER == "nine" else 9.0)); n = WHILE     # the morning, tightened while she answers
def add(name, frames, blend=0):
    global n
    at[name] = n / FPS; parts.append((frames, blend)); n += len(frames)
add("morning goes on", film[AFTER:SHUT], 5); add("morning closes", slowed(PULL, 1.9, 3.17, .75)); add("dark", black(1.2))
add("evening", film[OPEN:OPEN + 20]); add("asks", old[f(2.3):f(4.75)], 4)                         # "How long was I off?"
wait = new[f(2.3):f(3.2)]; add("listens", np.concatenate([wait, wait[::-1], new[f(2.3):f(6.55)]]), 5)   # her answer and her question; "Nothing."
gx, gy = np.meshgrid(np.arange(W), np.arange(H)); m = np.clip((1.1 - np.hypot((gx - 636) / 142, (gy - 238) / 176)) / .1, 0, 1)[None, :, :, None]
head = new[f(7.4):191]; body = new[f(6.55)][None]; add("I'm off", (head * m + body * (1 - m)).astype(np.uint8), 4)     # his face only: the door waits
add("beat", new[f(6.6):f(7.2)], 4); add("evening closes", slowed(OLD, 5.55, 8.0, .85), 5); add("end", black(2.6))
total = n / FPS
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", f"{TMP}/ev.mp4"], stdin=subprocess.PIPE)
for k in range(WHILE): enc.stdin.write(film[k].tobytes())
last = film[WHILE - 1]
for frames, blend in parts:
    prev = last.astype(np.float32)
    for i, x in enumerate(frames):
        if i < blend: b = (i + 1) / (blend + 1); x = (prev * (1 - b) + x * b).astype(np.uint8)
        enc.stdin.write(x.tobytes()); last = x
enc.stdin.close(); assert enc.wait() == 0
# sound
sound, o, w, said = load(FILM), load(OLD), load(NEW), load(SAID); his = speech(part(sound, 15.7, 16.6)); hers = his * .066 / .085; mix = np.zeros((int(total * SR) + 2 * SR, 2)); log = {}
def put(x, s): i = int(s * SR); mix[i:i + len(x)] += x; return round(s + len(x) / SR, 2)
X = .05; A = SHUT / FPS; B = M + 5.7; put(fade(part(sound, 0, B), .001, X), 0)
hum = part(load("out/cut9-shuts.mp4"), .1, 1.1); hum *= np.sqrt((part(sound, A + .7, A + 1.15) ** 2).mean() / (hum ** 2).mean()); s = B - X; L = at["end"]
while s < L: put(fade(hum, X if s < B else .3, .3)[:int((L - s) * SR)], s); s += .7
thud = fade(part(sound, A + .37, A + .6), .004, .08); put(thud, at["dark"] - .06); put(fade(part(sound, OPEN / FPS, OPEN / FPS + .14), .004, .05), at["evening"])
def man(name, src, a, b, t, out=.08): x = part(src, a, b); log[name] = (round(t, 2), put(fade(x * his / speech(x), .04, out), t))
E = at["asks"] - 2.3; man("how long", o, 3.26, 4.3, E + 3.26, .1)
E = at["listens"]; man("nothing", w, 5.74, 6.42, E + len(wait) * 2 / FPS + 3.44); man("I'm off", w, 7.52, 8.2, at["I'm off"] + .12, .2)
rng = np.random.default_rng(2); r = int(.35 * SR); ir = rng.normal(size=(r, 2)) * np.exp(-np.arange(r) / SR * 16)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
def her(name, x, t):                                             # the same room as cut 9
    x = fade(x, .03, .06); z = len(x) + r; F = np.fft.rfft(x, z, axis=0); q = np.fft.rfftfreq(z, 1 / SR)[:, None]
    F = F * (1 / np.sqrt(1 + (q / 6500) ** 4)) * (q / np.sqrt(q ** 2 + 120 ** 2)) ** 2; y = np.fft.irfft(F * (1 + .16 * np.fft.rfft(ir, z, axis=0)), z, axis=0)
    log[name] = (round(t, 2), round(put(y * hers / speech(y), t) - r / SR, 2)); return log[name][1]
tired = load(TIRED); t = M + 6.1
if ANSWER == "nine": t = her("nine hours", np.concatenate([np.zeros((1500, 2)), load("assets/morning-nine.wav"), np.zeros((3000, 2))]), t) + .45
her("what else", part(tired, 4.88, 5.66), t)
t = her("you ask that every time", part(tired, 2.18, 3.78), at["asks"] - 2.3 + 4.6); her("her question", part(said, 5.58, 7.95), t + .4)
k = int(L * SR); mix[k:] = 0; mix[k - 480:k] *= np.linspace(1, 0, 480)[:, None]; put(thud, L - .06)      # the door shuts, and the hum stops with him
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); mix.astype(np.float32).tofile(f"{TMP}/ev.f32")
ff("-i", f"{TMP}/ev.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/ev.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print({k: round(v, 2) for k, v in at.items()}, log, "total", round(total, 2))
