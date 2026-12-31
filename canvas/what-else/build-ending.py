"""The film with its new ending: cut 11 up to the second time he shuts the door, then the evening. "Butter." He starts to shut the door, she asks him his own
question from the table, he answers "Nothing. I'm off" and shuts it. Needs ffmpeg and numpy.
Usage, from this folder: python build-ending.py <temp folder> <output.mp4> [folder with cut 11 and clip 16, default out] [youre]
youre: she asks "What do you do when you're not asking me anything?" instead of "when I'm not asking you"."""
import subprocess, sys, numpy as np
TMP, OUT = sys.argv[1:3]; D = (sys.argv[3:] or ["out"])[0]; SR, FPS = 48000, 24
FILM, EVE, SAID = f"{D}/cut11-agent.mp4", f"{D}/clip16-askback-evening-r1.mp4", "out/voice-gacrux-r4.mp4"
QUESTION = (5.58, 7.95) if "youre" in sys.argv[4:] else (2.04, 4.43)
f = lambda s: round(s * FPS)
def ff(*a, **k): return subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, **k)
def size(src): return tuple(map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
                                                    capture_output=True, text=True, check=True).stdout.strip().strip(",").split(",")))
W, H = size(FILM); assert size(EVE) == (W, H), "cut 11 and clip 16 must be the same size"
def load(src): return np.frombuffer(ff("-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-", capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def video(src): return np.frombuffer(ff("-i", src, "-an", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-", capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
def slowed(a, b, sp):                                            # slow motion with in-between frames, as in build-cut.py
    key = f"{TMP}/slow-{a}.mp4"
    ff("-ss", str(a - .25), "-t", str(b - a + .5), "-i", EVE, "-an", "-vf", f"setpts=(PTS-STARTPTS)/{sp},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1", "-c:v", "libx264", "-crf", "8", key)
    i = f(.25 / sp); return video(key)[i:i + f((b - a) / sp)]
part = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
def fade(x, i, o):
    x = x.copy(); i, o = max(int(i * SR), 1), max(int(o * SR), 1); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def speech(x): e = np.abs(x).max(1); return np.sqrt((x[e > .15 * e.max()] ** 2).mean())
film = video(FILM); dark = film.reshape(len(film), -1)[:, ::997].mean(1) < 2                  # black frames
SHUT = [k for k in range(1, len(film)) if dark[k] and not dark[k - 1]][-2]; OPEN = next(k for k in range(SHUT, len(film)) if not dark[k])
eve = video(EVE); at = {}; n = OPEN; parts = []
def add(name, frames, blend=0):
    global n
    at[name] = n / FPS; parts.append((frames, blend)); n += len(frames)
# his hand only holds the rack in the first, short pull. So that pull opens the scene (backwards), and lends its body and door to the last one
add("opens", slowed(.9, 1.5, .75)[::-1]); add("butter", eve[:f(4.0)], 4); add("nothing", eve[f(5.3):f(6.5)], 4)
face = eve[f(6.9):190]; door = slowed(.85, 1.5, .65); wait = len(face) - len(door); door = np.concatenate([np.repeat(door[:1], max(wait, 0), 0), door])[-len(face):]
gx, gy = np.meshgrid(np.arange(W) / W * 1280, np.arange(H) / H * 720)                          # only his head from the later frames: the shoulder drops there
m = np.clip((1.1 - np.hypot((gx - 636) / 142, (gy - 238) / 176)) / .1, 0, 1)[None, :, :, None]
add("shuts", (face * m + door * (1 - m)).astype(np.uint8), 4)
END = f(2.6); L = n / FPS; total = L + END / FPS                                              # L: the dark lands on "off"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", f"{TMP}/end.mp4"], stdin=subprocess.PIPE)
for k in range(OPEN): enc.stdin.write(film[k].tobytes())
last = film[OPEN - 1]
for frames, blend in parts:
    prev = last.astype(np.float32)
    for i, x in enumerate(frames):
        if i < blend: b = (i + 1) / (blend + 1); x = (prev * (1 - b) + x * b).astype(np.uint8)
        enc.stdin.write(x.tobytes()); last = x
enc.stdin.write(bytes(W * H * 3 * END)); enc.stdin.close(); assert enc.wait() == 0
# sound
old, new, said = load(FILM), load(EVE), load(SAID); his = speech(part(old, 15.7, 16.6)); hers = his * .066 / .085; mix = np.zeros((int(total * SR) + 2 * SR, 2)); log = {}
def put(x, s): i = int(s * SR); mix[i:i + len(x)] += x; return round(s + len(x) / SR, 2)
X = .05; A = OPEN / FPS + .16; put(fade(part(old, 0, A), .001, X), 0)                          # with the sound of the door opening
hum = part(load("out/cut9-shuts.mp4"), .1, 1.1); s = A - X; hum *= np.sqrt((part(old, SHUT / FPS + .7, SHUT / FPS + 1.15) ** 2).mean() / (hum ** 2).mean())
while s < L: put(fade(hum, X if s < A else .3, .3)[:int((L - s) * SR)], s); s += .7
def man(name, a, b, t, out=.08): x = part(new, a, b); log[name] = (round(t, 2), put(fade(x * his / speech(x), .04, out), t))
man("butter", .32, .95, at["butter"] + .32); man("nothing", 5.74, 6.38, at["nothing"] + .44); man("I'm off", 7.54, 7.95, at["shuts"] + .64, .015)
rng = np.random.default_rng(2); r = int(.35 * SR); ir = rng.normal(size=(r, 2)) * np.exp(-np.arange(r) / SR * 16)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
ask = fade(part(said, *QUESTION), .03, .06); z = len(ask) + r; F = np.fft.rfft(ask, z, axis=0); q = np.fft.rfftfreq(z, 1 / SR)[:, None]   # the same room as cut 9
F = F * (1 / np.sqrt(1 + (q / 6500) ** 4)) * (q / np.sqrt(q ** 2 + 120 ** 2)) ** 2; z = np.fft.irfft(F * (1 + .16 * np.fft.rfft(ir, z, axis=0)), z, axis=0)
t = at["butter"] + 1.2; log["her question"] = (round(t, 2), round(put(z * hers / speech(z), t) - r / SR, 2))
k = int(L * SR); mix[k:] = 0; mix[k - 480:k] *= np.linspace(1, 0, 480)[:, None]
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); mix.astype(np.float32).tofile(f"{TMP}/end.f32")
ff("-i", f"{TMP}/end.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/end.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print({k: round(v, 2) for k, v in at.items()}, log, "dark", round(L, 2), "total", round(total, 2))
