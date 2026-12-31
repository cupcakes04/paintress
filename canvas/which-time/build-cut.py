"""The film: he shuts the door himself. Night and evening are one Flow clip each; the morning is an acting clip plus a separate pull of
the door. Each pull is played backwards to open its scene. Needs ffmpeg and numpy.
Usage, from this folder: python build-cut.py <temp folder> <output.mp4> [folder with the four picture clips, default out]
For full quality, put the 1080p versions in out/1080 under the same names and pass that folder: the size is read from the clips.
build-cut8.py makes the earlier version, in which the door drifts shut by itself."""
import subprocess, sys, numpy as np
TMP, OUT = sys.argv[1:3]; CLIPS = (sys.argv[3:] or ["out"])[0]; SR, FPS = 48000, 24
NIGHT, MORN, EVE = f"{CLIPS}/clip9-shuts-night-r1.mp4", f"{CLIPS}/clip10-shuts-morning-r1.mp4", f"{CLIPS}/clip11-shuts-evening-r1.mp4"
PULL = f"{CLIPS}/clip12-pull-morning-r1.mp4"      # the morning pull: in the acting clip his other arm comes across
THUD, SAID = "out/clip5-door-morning-r1.mp4", "out/voice-gacrux-r1.mp4"      # only their sound is used
# The light goes out before the door reaches him and before his hand slips off the rack; the thud follows in the dark. From, to (seconds):
PN, PM, PE = (5.9, 6.72), (1.2, 1.9), (5.75, 6.58)
SLOW = .6                            # an absent-minded pull
# the unseen voice, from Flow: seconds of "You ask that every time." and "What else?"
VOICE = [(2.18, 3.78), (4.88, 5.66)]
OFF = 4.16                           # evening clip: the end of "off"
# (name, source, start, end, reversed, speed, frames to blend with the previous part)
SEG = [("dark0", None, 0, 1.2, 0, 1, 0),
       ("openN", NIGHT, *PN, 1, 1, 0), ("night", NIGHT, 0, PN[0], 0, 1, 4), ("closeN", NIGHT, *PN, 0, SLOW, 0),
       ("dark1", None, 0, 1.3, 0, 1, 0),
       ("openM", PULL, *PM, 1, 1, 0), ("morn", MORN, 0, 10.7, 0, 1, 4), ("closeM", PULL, *PM, 0, SLOW, 5),
       ("dark2", None, 0, 1.3, 0, 1, 0),
       ("openE", EVE, *PE, 1, 1, 0), ("eve", EVE, 0, OFF, 0, 1, 4),
       ("end", None, 0, 2.6, 0, 1, 0)]
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def size(src): return tuple(map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                                     "-of", "csv=p=0", src], capture_output=True, text=True, check=True).stdout.strip().strip(",").split(",")))
W, H = size(NIGHT); assert all(size(c) == (W, H) for c in (MORN, EVE, PULL)), "the four picture clips must be the same size"
cache = {}
def frames(src):
    if src not in cache:
        cache.clear()                                            # one clip at a time: a 1080p clip takes up to 2 GB
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-an", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        cache[src] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return cache[src]
def slowed(src, a, b, sp):                                       # slow motion with in-between frames, so it doesn't stutter
    key = f"{TMP}/slow-{a}-{src.split('/')[-1][:6]}.mp4"
    ff("-ss", str(a - .25), "-t", str(b - a + .5), "-i", src, "-an", "-vf", f"setpts=(PTS-STARTPTS)/{sp},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1", "-c:v", "libx264", "-crf", "8", key)
    return frames(key)[round(.25 / sp * FPS):]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", f"{TMP}/cut.mp4"], stdin=subprocess.PIPE)
at, n, last = {}, 0, np.zeros((H, W, 3), np.uint8)
for name, src, a, b, rev, sp, blend in SEG:
    k = round((b - a) / sp * FPS); slow = slowed(src, a, b, sp) if sp < 1 else None; at[name] = n / FPS; prev = last.astype(np.float32)
    for i in range(k):
        if src is None: f = np.zeros((H, W, 3), np.uint8)
        elif slow is not None: f = slow[min(i, len(slow) - 1)]
        else:
            v = frames(src); t = a + i / FPS * sp; t = b - 1 / FPS - (t - a) if rev else t
            f = v[min(max(round(t * FPS), 0), len(v) - 1)]
        if src and i < blend: m = (i + 1) / (blend + 1); f = (prev * (1 - m) + f * m).astype(np.uint8)
        enc.stdin.write(f.tobytes()); last = f
    n += k
enc.stdin.close(); assert enc.wait() == 0; total = n / FPS

def load(src): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                                               capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
rms = lambda x: np.sqrt((x ** 2).mean()); part = lambda x, a, b: x[int(a * SR):int(b * SR)]
mix = np.zeros((int(total * SR) + 2 * SR, 2))
def put(x, s, g=1.0): i = int(s * SR); mix[i:i + len(x)] += x * g; return s + len(x) / SR
night, morn, eve, doorm = map(load, (NIGHT, MORN, EVE, THUD))
stop = at["end"]; hum = part(morn, 5.6, 8.8); hum = hum * .012 / rms(hum); s = 0.0      # one hum under everything
while s < stop: h = fade(hum, .5, .5)[:int((stop - s) * SR)]; put(h, s); s += len(hum) / SR - .5
def line(clip, a, b, start, loud=.085, out=.08):                 # a line spoken in a clip, at one loudness throughout
    x = part(clip, a, b); env = np.abs(x).max(1) > .15 * np.abs(x).max(); return put(fade(x * loud / rms(x[env]), .06, out), start)
line(night, 2.38, 2.95, at["night"] + 2.38); line(night, 4.5, 5.05, at["night"] + 4.5)
and_ = at["closeN"] + .86; line(night, 6.68, 6.68 + at["dark1"] - and_ + .03, and_, out=.03)      # cut off by the dark
line(morn, .28, .95, at["morn"] + .28); line(morn, 4.06, 5.0, at["morn"] + 4.06)
line(eve, .54, 1.05, at["eve"] + .54); line(eve, 3.26, OFF, at["eve"] + 3.26, out=.015)         # the dark lands on "off"
def thud(clip, a, b, start, peak): x = fade(part(clip, a, b), .004, .06); put(x * peak / np.abs(x).max(), start)
thud(doorm, 3.83, 4.0, at["dark1"] + .38, .3); thud(doorm, 3.83, 4.0, at["dark2"] + .38, .3)
for k in ("openN", "openM", "openE"): thud(doorm, 3.83, 3.95, at[k], .09)
rng = np.random.default_rng(2); m = int(.35 * SR); ir = rng.normal(size=(m, 2)) * np.exp(-np.arange(m) / SR * 16)[:, None]   # a small kitchen
ir /= np.sqrt((ir ** 2).sum(0)); log = {}
said = load(SAID)
def voice(n_, start, loud=.066):                                 # the unseen voice: a bit quieter than his, a touch of the room
    x = fade(part(said, *VOICE[n_]), .03, .08); size = len(x) + m; F = np.fft.rfft(x, size, axis=0); f = np.fft.rfftfreq(size, 1 / SR)[:, None]
    F = F * (1 / np.sqrt(1 + (f / 6500) ** 4)) * (f / np.sqrt(f ** 2 + 120 ** 2)) ** 2; y = np.fft.irfft(F * (1 + .16 * np.fft.rfft(ir, size, axis=0)), size, axis=0)
    env = np.abs(y).max(1) > .15 * np.abs(y).max(); log[n_] = (round(start, 2), round(put(y * loud / rms(y[env]), start) - m / SR, 2))
voice(0, at["morn"] + 6.1); voice(1, at["morn"] + 8.35)
mix = mix[:int(total * SR)]; k = int(stop * SR); mix[k:] = 0; mix[k - 480:k] *= np.linspace(1, 0, 480)[:, None]
mix *= .8 / np.abs(mix).max(); mix.astype(np.float32).tofile(f"{TMP}/cutmix.f32")
ff("-i", f"{TMP}/cut.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/cutmix.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print({k: round(v, 2) for k, v in at.items()}, "total", round(total, 2)); print("and", round(and_, 2), log)
