"""The whole film: the opening from cut 11, then the three fridge scenes. He pulls the door, and the light goes out before it is shut. Needs ffmpeg, numpy and opencv.
Usage, from this folder: python build-film.py <temp folder> <output.mp4> standing|going|go [folder with the opening and the picture clips, default out]
going: he says "I'm going offline". go: "Nothing. I go offline". standing: "I don't know. I was just standing h".
The opening comes from: python build-opening.py <temp folder> out/cut22-opening.mp4 out tryagain
For full quality, put the 1080p versions in one folder under the same names: the size is read from the clips. The sound always comes from out/."""
import subprocess, sys, numpy as np, cv2
TMP, OUT, LINE = sys.argv[1:4]; D = (sys.argv[4:] or ["out"])[0]; SR, FPS = 48000, 24
OPENING, ACT = "cut22-opening", dict(night="clip9-shuts-night-r1", morning="clip10-shuts-morning-r1", evening="clip23-evening-r1")
# He pulls the door, and it goes black on the thud, before his hand slips off and before the door reaches him. Each pull, played backwards, opens its scene. Clip, from, to (seconds):
PULL = dict(night=("clip9-shuts-night-r1", 5.9, 6.72), morning=("clip12-pull-morning-r1", 1.2, 1.9), evening=("clip11-shuts-evening-r1", 5.75, 6.58))
CLOSE = dict(PULL, morning=("clip27-butter-pull-morning-r1", .85, 1.83)); BU = (1.58, 1.83)       # in the morning he pulls while he says "Butter", and gets as far as "Bu"
BUTTER, BUTTER_END, ACT_FROM = "clip11-shuts-evening-r1", 1.9, .3       # "Butter" comes from an older take; the evening take goes on from the same pose
# His answer, from its own clip: the parts of the picture that are used; the slip, from and to; where she cuts in; "Nothing."; "I'm off."
ANSWER, KEEP, SLIP, AGAIN, NOTHING, IM_OFF = dict(
    standing=("clip28-standing-evening-r1", [(.55, 7.0)], (1.42, 3.8), 3.66, (5.14, 5.62), (5.74, 6.24)),
    going=("clip25-goingoffline-evening-r1", [(.9, 4.75), (5.25, 7.0)], (1.55, 2.58), 2.46, (4.02, 4.6), (5.52, 6.1)),
    go=("clip26-gooffline-evening-r1", [(.72, 3.3), (3.75, 5.0), (5.25, 7.0)], (1.36, 2.58), 2.46, (4.36, 4.92), (5.5, 6.05)))[LINE]
f = lambda s: round(s * FPS)
def ff(*a, **k): return subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, **k)
def size(n): return tuple(map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f"{D}/{n}.mp4"],
                                                  capture_output=True, text=True, check=True).stdout.strip().strip(",").split(",")))
W, H = size(OPENING); assert all(size(n) == (W, H) for n in [*ACT.values(), *(p[0] for p in [*PULL.values(), *CLOSE.values()]), ANSWER]), "all picture clips must be the same size"
cache = {}
def video(n):
    if n not in cache:
        while len(cache) > 2: cache.pop(next(iter(cache)))
        cache[n] = np.frombuffer(ff("-i", f"{D}/{n}.mp4", *(["-t", "24"] if n == OPENING else []), "-an", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-", capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
    return cache[n]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", f"{TMP}/film.mp4"], stdin=subprocess.PIPE)
n, last, at = 0, None, {}
def shelf(scene):                                                # what he asked for in the last scene is on the shelf in the next (from build-shelf.py)
    x = np.frombuffer(ff("-i", f"assets/shelf-{scene}.png", "-vf", f"scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgba", "-", capture_output=True).stdout, np.uint8).reshape(H, W, 4).astype(np.float32)
    y, z = np.where(x[..., 3] > 0); box = np.s_[y.min():y.max() + 1, z.min():z.max() + 1]; x = x[box]; return box, x[..., :3], x[..., 3:] / 255
food = None
# Joins: the new clip gets the light of the old one, which then fades out over two seconds, and his pose glides from one to the other. A plain cross-fade made him blurred.
GLIDE, SETTLE = 9, 48
grey = lambda x: cv2.cvtColor(x, cv2.COLOR_RGB2GRAY); DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); GX, GY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
q = lambda a, b: slice(int(a * W / 1280), int(b * W / 1280)); WALLS = [(q(60, 500), q(20, 230)), (q(60, 500), q(1070, 1260))]
light = lambda x: np.mean([x[w].reshape(-1, 3).mean(0) for w in WALLS], 0)
def moved(x, flow, k): return cv2.remap(x, GX + flow[..., 0] * k, GY + flow[..., 1] * k, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def glide(a, b, m):                                              # m from 0 (picture a) to 1 (picture b)
    ab, ba = (cv2.GaussianBlur(DIS.calc(grey(i), grey(j), None), (0, 0), 3 * W / 1280) for i, j in ((a, b), (b, a)))
    k = np.clip((m - .5) * 3 + .5, 0, 1)                         # both are in the same place by then, so the change itself can be short
    return np.clip(np.round(moved(a, ba, m) * (1 - k) + moved(b, ab, 1 - m) * k), 0, 255).astype(np.uint8)
def show(frames, blend=0):
    global n, last
    prev = last; gain = None
    for i, x in enumerate(frames):
        if blend and i < SETTLE:
            if gain is None: gain = np.clip(light(prev) / light(x), .9, 1.1) - 1
            x = np.clip(np.round(x * (1 + gain * (1 - i / SETTLE)).astype(np.float32)), 0, 255).astype(np.uint8)
            if i < GLIDE: t = (i + 1) / (GLIDE + 1); x = glide(prev, x, t * t * (3 - 2 * t))
        last = x; n += 1
        if food: box, c, a = food; x = x.copy(); x[box] = np.round(x[box] * (1 - a) + c * a)
        enc.stdin.write(x.tobytes())
black = lambda s: (np.zeros((H, W, 3), np.uint8) for _ in range(f(s)))
span = lambda name, a, b: (video(name)[k] for k in range(f(a), min(f(b), len(video(name)))))
def door_closes(scene): at[scene + " closes"] = n / FPS; show(span(*CLOSE[scene]), 5); at[scene + " dark"] = n / FPS
def door_opens(scene): at[scene + " opens"] = n / FPS; c, a, b = PULL[scene]; show(list(span(c, a, b))[::-1]); at[scene] = n / FPS
# the opening, up to the end of the black before the fridge
v = video(OPENING); dark = v.reshape(len(v), -1)[:, ::997].mean(1) < 2; starts = [k for k in range(1, len(v)) if not dark[k] and dark[k - 1]]; FRIDGE = starts[1]
show(v[k] for k in range(FRIDGE)); TABLE = max(k for k in range(FRIDGE) if not dark[k]) / FPS; del v; cache.clear()
door_opens("night"); show(span(ACT["night"], 0, 5.9), 4); door_closes("night"); food = None; show(black(1.3))
food = shelf("morning"); door_opens("morning"); show(span(ACT["morning"], 0, 6.9), 4); show(span(ACT["morning"], 7.9, 9.9), 5); door_closes("morning"); food = None; show(black(1.3))
WAIT = (5.9, 6.4)                                                # he listens a little longer: this stretch runs back and forth
food = shelf("evening"); door_opens("evening"); show(span(BUTTER, 0, BUTTER_END), 4); show(span(ACT["evening"], ACT_FROM, WAIT[1]), 5); w = list(span(ACT["evening"], *WAIT)); show(w[::-1] + w); show(span(ACT["evening"], WAIT[1], 6.9)); where = []
for a, b in KEEP: where.append((a, b, n / FPS)); show(span(ANSWER, a, b), 5)
def there(t): return next(s + t - a for a, b, s in where if a <= t < b)      # when a moment of the answer clip is on screen

door_closes("evening"); food = None; show(black(4.2)); enc.stdin.close(); assert enc.wait() == 0; total = n / FPS; EXTRA = 2 * len(w) / FPS
# sound
def load(name): return np.frombuffer(ff("-i", f"out/{name}.mp4", "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-", capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
part = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
def fade(x, i, o):
    x = x.copy(); i, o = max(int(i * SR), 1), max(int(o * SR), 1); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def speech(x): e = np.abs(x).max(1); return np.sqrt((x[e > .15 * e.max()] ** 2).mean())
old = load(OPENING); his = speech(part(old, 15.7, 16.6)); hers = his * .066 / .085; mix = np.zeros((int(total * SR) + 2 * SR, 2)); log = {}
def put(x, s): i = int(s * SR); mix[i:i + len(x)] += x; return round(s + len(x) / SR, 2)
X = .05; B = TABLE + .55; put(fade(part(old, 0, B), .001, X), 0); L = at["evening dark"]
hum = part(load("cut9-shuts"), .1, 1.1); hum *= np.sqrt((part(old, TABLE + .3, TABLE + .6) ** 2).mean() / (hum ** 2).mean()); s = B - X
while s < L: put(fade(hum, X if s < B else .3, .3)[:int((L - s) * SR)], s); s += .7
door = load("clip5-door-morning-r1"); shut = np.abs(part(old, 44.9, 45.6)).max(); ref = shut / .3        # as loud as in the approved fridge scenes
def thud(a, b, s, peak): x = fade(part(door, a, b), .004, .06); put(x * peak * ref / np.abs(x).max(), s)
for scene in ACT: thud(3.83, 3.95, at[scene + " opens"], .09); thud(3.83, 4.0, at[scene + " dark"] - .02, .3) if scene != "evening" else None
clip = {k: load(v) for k, v in ACT.items()}; clip["butter"] = load(BUTTER); clip["answer"] = load(ANSWER); clip["bu"] = load(CLOSE["morning"][0])
def man(name, scene, a, b, s, out=.08): x = part(clip[scene], a, b); log[name] = (round(s, 2), put(fade(x * his / speech(x), .04, out), s))
N, M, E = at["night"], at["morning"], at["evening"] + f(BUTTER_END) / FPS - f(ACT_FROM) / FPS
man("milk", "night", 2.38, 2.95, N + 2.38); man("bread", "night", 4.5, 5.05, N + 4.5); man("and", "night", 6.68, 7.2, at["night dark"] - .5, .03)
man("eggs", "morning", .28, .95, M + .28); man("how long 1", "morning", 4.06, 5.15, M + 4.06, .15)
man("bu", "bu", *BU, at["morning closes"] + BU[0] - CLOSE["morning"][1], .015); man("butter", "butter", .32, 1.05, at["evening"] + .32); man("how long 2", "evening", 2.06, 3.1, E + 2.06, .12); man("offline", "answer", *SLIP, there(SLIP[0]), .04); man("nothing", "answer", *NOTHING, there(NOTHING[0])); man("I'm off", "answer", *IM_OFF, there(IM_OFF[0]), .15)
rng = np.random.default_rng(2); r = int(.35 * SR); ir = rng.normal(size=(r, 2)) * np.exp(-np.arange(r) / SR * 16)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
def her(name, take, a, b, t):                                    # no longer from the phone: close, with little room
    x = fade(part(load(f"voice-gacrux-{take}"), a, b), .03, .08); z = len(x) + r; F = np.fft.rfft(x, z, axis=0); q = np.fft.rfftfreq(z, 1 / SR)[:, None]
    F = F * (1 / np.sqrt(1 + (q / 6500) ** 4)) * (q / np.sqrt(q ** 2 + 120 ** 2)) ** 2; y = np.fft.irfft(F * (1 + .08 * np.fft.rfft(ir, z, axis=0)), z, axis=0)
    log[name] = (round(t, 2), round(put(y * hers / speech(y), t) - r / SR, 2)); return log[name][1]
t = her("nine hours", "r5", 1.58, 2.78, M + 5.95); her("what else", "r5", 3.82, 4.58, t + .3)
t = her("every time", "r1", 2.18, 3.78, E + 3.5); her("her question", "r4", 5.58, 7.95, t + .4); her("again", "r6", 6.44, 7.08, there(AGAIN))
k = int(L * SR); mix[k:] = 0; mix[k - 480:k] *= np.linspace(1, 0, 480)[:, None]; thud(3.83, 4.0, L - .02, .3)     # the door shuts, and the hum stops with him
her("try again", "r6", 8.62, 9.42, L + 1.1)                      # nobody is there to answer
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); mix.astype(np.float32).tofile(f"{TMP}/film.f32")
ff("-i", f"{TMP}/film.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/film.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print({k: round(v, 2) for k, v in at.items()}); print(log, "total", round(total, 2))
