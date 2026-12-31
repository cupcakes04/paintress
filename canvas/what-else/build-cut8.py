"""Cut of the "mid-sentence" version, from the new Flow clips. Acting and door are separate clips that share a start still, so the
door clip played backwards opens exactly onto the acting. Needs ffmpeg, numpy, soundfile.
Usage, from this folder: python build-cut.py <temp folder> <output.mp4> [gacrux|schedar], the last being the take of the unseen voice"""
import subprocess, sys, numpy as np, soundfile as sf
TMP, OUT = sys.argv[1:3]; TAKE = (sys.argv[3:] or ["gacrux"])[0]; SR, FPS, W, H = 48000, 24, 1280, 720
NIGHT, MORN, EVE = "out/clip3-list-r1.mp4", "out/clip4-eggs-r1.mp4", "out/clip7-butter-r1.mp4"
DN, DM, DE = "out/clip6-door-night-r1.mp4", "out/clip5-door-morning-r1.mp4", "out/clip8-door-evening-r1.mp4"
# He stands where the door has to swing, so a door that closes all the way passes through him. The light goes out before it reaches him, and
# the thud follows in the dark. These are the last moments (seconds) at which each door is still clear of him.
CN, CM, CE = 2.05, 2.05, 1.6
# the unseen voice, from Flow: seconds of "You ask that every time." and "What else?"
VOICE = {"gacrux": [(2.18, 3.78), (4.88, 5.66)], "schedar": [(1.86, 3.34), (4.72, 5.46)]}[TAKE]
OFF = 4.5                            # evening clip: the end of "off"
AND = "and"                          # night, from his blink on: his face from the acting clip, the door from the door clip
# (name, source, start, end, reversed, speed, frames to blend with the previous part)
SEG = [("dark0", None, 0, 1.2, 0, 1, 0),
       ("openN", DN, 0, CN, 1, 1.4, 0), ("night", NIGHT, 0, 5.04, 0, 1, 4), ("closeN", AND, 0, 1.75, 0, 1, 3),
       ("dark1", None, 0, 1.3, 0, 1, 0),
       ("openM", DM, 0, CM, 1, 1.4, 0), ("morn", MORN, 0, 9.95, 0, 1, 4), ("closeM", DM, .9, CM, 0, 1, 5),
       ("dark2", None, 0, 1.3, 0, 1, 0),
       ("openE", DE, 0, CE, 1, 1.2, 0), ("eve", EVE, 0, OFF, 0, 1, 4),
       ("end", None, 0, 2.6, 0, 1, 0)]
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
cache = {}
def frames(src):
    if src not in cache:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-an", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        cache[src] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return cache[src]
SEAM = np.clip((np.arange(W) - 764) / 24, 0, 1)[None, :, None]     # left of this his face, right of it the door
def and_frame(t):                                                # his mouth opens at 6.3 s and is held on "And" while the door keeps moving
    face = min(5.04 + t, 6.40); door = min(1.16 + t * .8, 2.3)
    v, d = frames(NIGHT), frames(DN); return (v[round(face * FPS)] * (1 - SEAM) + d[round(door * FPS)] * SEAM).astype(np.uint8)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", f"{TMP}/cut.mp4"], stdin=subprocess.PIPE)
at, n, last = {}, 0, np.zeros((H, W, 3), np.uint8)
for name, src, a, b, rev, sp, blend in SEG:
    k = round((b - a) / sp * FPS); at[name] = n / FPS; prev = last.astype(np.float32)
    for i in range(k):
        if src is None: f = np.zeros((H, W, 3), np.uint8)
        elif src == AND: f = and_frame(i / FPS)
        else:
            v = frames(src); t = a + i / FPS * sp; t = b - 1 / FPS - (t - a) if rev else t
            f = v[min(max(round(t * FPS), 0), len(v) - 1)]
        if src and i < blend: m = (i + 1) / (blend + 1); f = (prev * (1 - m) + f * m).astype(np.uint8)
        enc.stdin.write(f.tobytes()); last = f
    n += k
enc.stdin.close(); assert enc.wait() == 0; total = n / FPS

def load(src): ff("-i", src, "-ac", "2", "-ar", str(SR), f"{TMP}/cut.wav"); return sf.read(f"{TMP}/cut.wav")[0]
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
rms = lambda x: np.sqrt((x ** 2).mean()); part = lambda x, a, b: x[int(a * SR):int(b * SR)]
mix = np.zeros((int(total * SR) + 2 * SR, 2))
def put(x, s, g=1.0): i = int(s * SR); mix[i:i + len(x)] += x * g; return s + len(x) / SR
night, morn, eve, doorm = map(load, (NIGHT, MORN, EVE, DM))
stop = at["end"]; hum = part(morn, 6.3, 9.3); hum = hum * .012 / rms(hum); s = 0.0      # one hum under everything
while s < stop: h = fade(hum, .5, .5)[:int((stop - s) * SR)]; put(h, s); s += len(hum) / SR - .5
def line(clip, a, b, start, loud=.085, out=.08):                 # a line spoken in a clip, at one loudness throughout
    x = part(clip, a, b); env = np.abs(x).max(1) > .15 * np.abs(x).max(); return put(fade(x * loud / rms(x[env]), .06, out), start)
line(night, 2.28, 3.0, at["night"] + 2.28); line(night, 3.8, 4.45, at["night"] + 3.8)
and_ = at["closeN"] + 1.28; line(night, 6.46, 6.46 + at["dark1"] - and_ + .03, and_, out=.03)      # cut off by the dark
line(morn, .38, 1.05, at["morn"] + .38); line(morn, 4.94, 6.0, at["morn"] + 4.94)
line(eve, .38, .95, at["eve"] + .38); line(eve, 3.52, OFF, at["eve"] + 3.52, out=.015)         # the dark lands on "off"
def thud(clip, a, b, start, peak): x = fade(part(clip, a, b), .004, .06); put(x * peak / np.abs(x).max(), start)
thud(doorm, 3.83, 4.0, at["dark1"] + .38, .3); thud(doorm, 3.83, 4.0, at["dark2"] + .38, .3)
for k in ("openN", "openM", "openE"): thud(doorm, 3.83, 3.95, at[k], .09)
rng = np.random.default_rng(2); m = int(.35 * SR); ir = rng.normal(size=(m, 2)) * np.exp(-np.arange(m) / SR * 16)[:, None]   # a small kitchen
ir /= np.sqrt((ir ** 2).sum(0)); log = {}
said = load(f"out/voice-{TAKE}-r1.mp4")
def voice(n_, start, loud=.066):                                 # the unseen voice: a bit quieter than his, a touch of the room
    x = fade(part(said, *VOICE[n_]), .03, .08); size = len(x) + m; F = np.fft.rfft(x, size, axis=0); f = np.fft.rfftfreq(size, 1 / SR)[:, None]
    F = F * (1 / np.sqrt(1 + (f / 6500) ** 4)) * (f / np.sqrt(f ** 2 + 120 ** 2)) ** 2; y = np.fft.irfft(F * (1 + .16 * np.fft.rfft(ir, size, axis=0)), size, axis=0)
    env = np.abs(y).max(1) > .15 * np.abs(y).max(); log[n_] = (round(start, 2), round(put(y * loud / rms(y[env]), start) - m / SR, 2))
voice(0, at["morn"] + 6.8); voice(1, at["morn"] + 8.75)
mix = mix[:int(total * SR)]; k = int(stop * SR); mix[k:] = 0; mix[k - 480:k] *= np.linspace(1, 0, 480)[:, None]
mix *= .8 / np.abs(mix).max(); sf.write(f"{TMP}/cutmix.wav", mix, SR)
ff("-i", f"{TMP}/cut.mp4", "-i", f"{TMP}/cutmix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print({k: round(v, 2) for k, v in at.items()}, "total", round(total, 2)); print("and", round(and_, 2), log)
