"""The new opening (he talks to his agent at the kitchen table), joined to all of cut 9. Needs ffmpeg and numpy.
Usage, from this folder: python build-opening.py <temp folder> <output.mp4> [folder with the picture clips and cut 9, default out] [real | tryagain | howlong | nice]
tryagain: cut 20. As real, but with "Text Mum back." "'I miss you t" "Try again." "'Busy this week.'" "Send it." instead of the dentist.
real: cut 11, with "For how long?" "Until you ask." from Flow. Without a version: cut 10, with "Do you notice?" "No."
Drafts with stand-in voices, instead of "Do you notice?" and "No". howlong: "For how long?" "Until you ask." nice: "Must be nice." "I wouldn't know". """
import subprocess, sys, numpy as np
TMP, OUT = sys.argv[1:3]; D = (sys.argv[3:] or ["out"])[0]; DRAFT = {"howlong": ("open-howlong", "open-until"), "nice": ("open-nice", "open-know")}[sys.argv[4]] if sys.argv[4:] and sys.argv[4] not in ("real", "tryagain") else None; TRY = sys.argv[4:] == ["tryagain"]; REAL = TRY or sys.argv[4:] == ["real"]; SR, FPS = 48000, 24
WIDE, CLOSE, CUT = f"{D}/clip24-table-tryagain-r1.mp4" if TRY else f"{D}/clip13-table-r1.mp4", f"{D}/clip15-close-howlong-r1.mp4" if REAL else f"{D}/clip14-close-r1.mp4", f"{D}/cut9-shuts.mp4"
SAID = "out/voice-gacrux-r2.mp4"
def ff(*a, **k): return subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, **k)
def load(src): return np.frombuffer(ff("-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-", capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
part = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def speech(x): e = np.abs(x).max(1); return np.sqrt((x[e > .15 * e.max()] ** 2).mean())
def size(src): return tuple(map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
                                                    capture_output=True, text=True, check=True).stdout.strip().strip(",").split(",")))
W, H = size(WIDE); assert size(CLOSE) == size(CUT) == (W, H), "the clips and cut 9 must be the same size"
f = lambda s: round(s * FPS)
# picture, in frames: black, the wide clip, the close clip with a longer pause before "We need food", then cut 9 (its first black is shortened)
BLACK, WIDE_END, PA, PB, CLOSE_END, CUT_IN = f(.8), f(9.75), f(7.0 if DRAFT or REAL else 7.25), f(7.667 if REAL else 7.75), f(9.85), f(.2)
wide = list(range(0, WIDE_END)); close = list(range(0, PB)) + list(range(PB - 1, PA - 1, -1)) + list(range(PA, CLOSE_END)); film = list(range(CUT_IN, 770))
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", f"{TMP}/open.mp4"], stdin=subprocess.PIPE)
enc.stdin.write(bytes(W * H * 3 * BLACK))
for src, order in ((WIDE, wide), (CLOSE, close), (CUT, film)):
    raw = np.frombuffer(ff("-i", src, "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-", capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
    for k in order: enc.stdin.write(raw[min(k, len(raw) - 1)].tobytes())
    del raw
enc.stdin.close(); assert enc.wait() == 0
A = BLACK / FPS; B = A + len(wide) / FPS; C = B + len(close) / FPS; total = C + len(film) / FPS; extra = 2 * (PB - PA) / FPS
# sound
cut, w, c, said = map(load, (CUT, WIDE, CLOSE, SAID)); his = speech(part(cut, 15.39, 16.3)); hers = his * .066 / .085
mix = np.zeros((int(total * SR) + 2 * SR, 2)); log = {}
def put(x, s): i = int(s * SR); mix[i:i + len(x)] += x; return s + len(x) / SR
X = .05; put(fade(part(cut, CUT_IN / FPS, 32.08), X, X), C)
# the closed fridge hums in the room, and comes up when we are inside it
hum = part(cut, .1, 1.1); F = np.fft.rfft(hum, axis=0); fr = np.fft.rfftfreq(len(hum), 1 / SR)[:, None]; hum = fade(np.fft.irfft(F / np.sqrt(1 + (fr / 300) ** 4), len(hum), axis=0), .3, .3)
L = int((C + X) * SR); bed = np.zeros((L, 2)); i = 0
while i < L: m = min(len(hum), L - i); bed[i:i + m] += hum[:m]; i += len(hum) - int(.3 * SR)
g = np.interp(np.arange(L) / SR, [0, .5, C - .25, C + X], [0, .4, .4, 1])[:, None]; put(fade(bed * g, .01, X), 0)
def man(name, clip, a, b, at): x = part(clip, a, b); log[name] = (round(at, 2), round(put(fade(x * his / speech(x), .05, .1), at), 2))
if TRY: man("text mum", w, 1.1, 2.14, A + 1.1); man("try again", w, 3.5, 4.2, A + 3.5); man("send it", w, 6.3, 6.8, A + 6.3)
else: man("dentist", w, 1.08, 2.95, A + 1.08); man("mum", w, 4.25, 5.45, A + 4.25)
if REAL: man("what do you do", c, .56, 2.8, B + .56); man("how long", c, 5.12, 6.1, B + 5.12); man("food", c, 8.55, 9.6, B + 8.55 + extra)
else: man("what do you do", c, .42, 2.82, B + .42); man(DRAFT[0], load(f"assets/{DRAFT[0]}.wav"), 0, 9, B + 5.36) if DRAFT else man("notice", c, 5.32, 6.32, B + 5.32); man("food", c, 8.34, 9.32, B + 8.34 + extra)
rng = np.random.default_rng(2); m = int(.35 * SR); ir = rng.normal(size=(m, 2)) * np.exp(-np.arange(m) / SR * 16)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))   # the same room as cut 9
def her(name, bits, at, said=said):                      # each bit: from, to, the pause after it
    y = np.zeros((0, 2))
    for a, b, gap in bits: y = np.concatenate([y, fade(part(said, a, b), .03, .06), np.zeros((int(gap * SR), 2))])
    n = len(y) + m; F = np.fft.rfft(y, n, axis=0); q = np.fft.rfftfreq(n, 1 / SR)[:, None]
    if TRY: F = F * (1 / np.sqrt(1 + (q / 3600) ** 8)) * (q / np.sqrt(q ** 2 + 380 ** 2)) ** 3 * (1 + .7 * np.exp(-np.log2(np.maximum(q, 1) / 1900) ** 2 / .5))    # from the phone on the table
    else: F = F * (1 / np.sqrt(1 + (q / 6500) ** 4)) * (q / np.sqrt(q ** 2 + 120 ** 2)) ** 2
    z = np.fft.irfft(F * (1 + .16 * np.fft.rfft(ir, n, axis=0)), n, axis=0)
    log[name] = (round(at, 2), round(put(z * hers / speech(z), at) - m / SR, 2))
if TRY:                                                          # he cuts her off in the middle of "too"
    new = load("out/voice-gacrux-r6.mp4"); her("I miss you t", [(1.70, 2.42, 0)], A + 2.92, new); her("busy", [(4.36, 5.26, 0)], A + 4.85, new)
    her("done, what else", [(3.04, 3.62, .2), (3.92, 4.68, 0)], A + 7.05)
else:
    her("done", [(1.70, 2.26, 0)], A + 3.3); her("done, what else", [(3.04, 3.62, .2), (3.92, 4.68, 0)], A + 5.85)
her("nothing, I'm off", [(5.70, 6.34, .15), (6.50, 7.05, 0)], B + 3.3)
if REAL: her("until you ask, what else", [(4.5, 5.72, .5), (6.67, 7.5, 0)], B + 6.55, load("out/voice-gacrux-r3.mp4"))
elif DRAFT:
    new = load(f"assets/{DRAFT[1]}.wav"); real = part(said, 8.94, 9.72); n = len(new) / SR
    her(DRAFT[1] + ", what else", [(0, n, .45), (n, n + .78, 0)], B + 6.7, np.concatenate([new * speech(real) / speech(new), real]))
else: her("no, what else", [(7.82, 8.38, .4), (8.94, 9.72, 0)], B + 6.7)
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); mix.astype(np.float32).tofile(f"{TMP}/open.f32")
ff("-i", f"{TMP}/open.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{TMP}/open.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
print("wide", round(A, 2), "close", round(B, 2), "cut 9", round(C, 2), "total", round(total, 2)); print(log)
