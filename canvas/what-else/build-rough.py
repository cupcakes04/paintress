"""Rough cut of Which Time? from Flow's clips. Needs ffmpeg, numpy, soundfile.
Usage, from this folder: python build-rough.py <operator.wav> <temp folder> <output.mp4> [smooth]
Held poses by default; "smooth" keeps the movement as Flow made it."""
import subprocess, sys, os, numpy as np, soundfile as sf
OP, TMP, OUT = sys.argv[1:4]; STEPPED = "smooth" not in sys.argv[4:]
N, M = "out/clip1-night-r1.mp4", "out/clip2-morning-r1.mp4"
SR = 48000
CONTEXT = [(1, .5), (2, 4.1), (3, 5.5), (4, 7.2)]   # the night talk: assets/night-<n>.wav, seconds into the look; [] for none
LOOP = True      # the ending: he asks again, and the dark lands on "off"
FLASHES = False  # the quick openings that set up "Which time?"
HUM = 2.0      # louder than in Flow's clip: the film ends on it stopping
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

# --- picture: (name, source, start, end, reversed, speed, held poses per second, grade, seconds to freeze the first frame) ---
LAST = 2.93        # in the morning clip: the moment the "f" of "off" ends
EVENING = "colorchannelmixer=rr=.92:gg=.68:bb=.48,"
DAWN = "colorchannelmixer=rr=.50:gg=.66:bb=.95,"   # multiplies, so black stays black
def flash(n, src, a, b, grade=""):                      # the door opens for a moment: same man, same spot
    return [(f"open{n}", src, a, b, 1, 2.5, 12, grade, 0), (f"hold{n}", src, a, a + 1 / 24, 0, 1, 24, grade, .5),
            (f"close{n}", src, a, b, 0, 2.5, 12, grade, 0), (f"dark{n}", "black", 0, .4, 0, 1, 24, "", 0)]
SEG = [("dark0", "black", 0, 1.0, 0, 1, 24, "", 0),
       ("open0", N, 5.2, 6.45, 1, 1, 8, "", 0), ("reach0", N, 4.2, 5.2, 1, 2, 8, "", 0),
       ("look", N, 0, 4.1, 0, 1, 8, "", 0), *([("look2", N, 0, 4.1, 1, 1, 8, "", 0)] if CONTEXT else []),   # there and back, for time
       ("reach1", N, 4.2, 5.2, 0, 2, 8, "", 0), ("close0", N, 5.2, 6.6, 0, 1, 8, "", 0),
       ("dark", "black", 0, .6, 0, 1, 24, "", 0),
       *(flash(1, N, 5.2, 6.45) + flash(2, N, 5.2, 6.45) + flash(3, M, 7.35, 9.0, DAWN) if FLASHES else []),
       ("dark9", "black", 0, .6, 0, 1, 24, "", 0),
       ("openM", M, 7.25, 9.0, 1, 1, 8, "", 0),
       ("ask", M, 0, 1.75, 0, 1, 8, "", 0), ("line", M, 1.75, 3.0, 0, 1, 12, "", 0),   # finer steps for the lips
       ("wait", M, 3.0, 9.2, 0, 1, 8, "", 0),
       *([("dark8", "black", 0, .9, 0, 1, 24, "", 0), ("openE", M, 7.25, 9.0, 1, 1.3, 8, EVENING, 0),
          ("pause", M, 1.0, 1.75, 0, 1, 8, EVENING, 0), ("again", M, 1.75, LAST, 0, 1, 12, EVENING, 0)] if LOOP else []),
       ("end", "black", 0, 2.0 if LOOP else 3.2, 0, 1, 24, "", 0)]
def picture(out, stepped):
    parts, t, starts = [], 0.0, {}
    for i, (name, src, a, b, rev, sp, hold, grade, freeze) in enumerate(SEG):
        p = f"{TMP}/seg{i}.mp4"; n = round((freeze or (b - a) / sp) * 24); starts[name] = t; t += n / 24
        enc = ["-frames:v", str(n), "-r", "24", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", p]
        if src == "black": ff("-f", "lavfi", "-i", "color=black:s=1280x720:r=24", *enc)
        else:
            f = f"trim={a}:{b},setpts=PTS-STARTPTS," + ("reverse,setpts=PTS-STARTPTS," if rev else "") + f"setpts=PTS/{sp},"
            f += f"fps={hold},fps=24," if stepped else "fps=24,"
            ff("-i", src, "-an", "-vf", f + grade + "tpad=stop_mode=clone:stop=24,setsar=1", *enc)
        parts.append(p)
    open(f"{TMP}/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    ff("-f", "concat", "-safe", "0", "-i", f"{TMP}/list.txt", "-c", "copy", out)
    return starts, t

# --- sound ---
def load(src):
    w = f"{TMP}/{os.path.basename(src)}.wav"; ff("-i", src, "-ac", "2", "-ar", str(SR), w); return sf.read(w)[0]
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR)
    if i: x[:i] *= np.linspace(0, 1, i)[:, None]
    if o: x[-o:] *= np.linspace(1, 0, o)[:, None]
    return x
def sound(starts, total, out):
    night, morn, op = load(N), load(M), load(OP)
    mix = np.zeros((int(total * SR) + SR, 2))
    def put(x, t, g=1.0): i = int(t * SR); mix[i:i + len(x)] += x[:len(mix) - i] * g
    cut = lambda x, a, b: x[int(a * SR):int(b * SR)]
    m0 = starts["ask"]                                    # when the morning clip's own time 0 falls
    off = starts["end"] + (0 if LOOP else 1.9)                            # when the hum clicks off
    hum = cut(morn, 3.3, 7.0); xf = 0.4
    bed = np.zeros_like(mix); t = 0.0                 # one hum under everything, looped
    while t < off:
        h = fade(hum, xf, xf); i = int(t * SR); h = h[:len(bed) - i]; bed[i:i + len(h)] += h; t += len(hum) / SR - xf
    a, b = int((m0 + 1.7) * SR), int((m0 + 3.1) * SR); r = int(.08 * SR)   # the clip's own sound carries his line
    env = np.ones(len(bed)); low = (HUM ** 2 - 1) ** .5 / HUM   # its hum adds to the bed
    env[a:b] = low; env[a - r:a] = np.linspace(1, low, r); env[b:b + r] = np.linspace(low, 1, r)
    if LOOP:
        m1 = starts["again"] - 1.75; a, b = int((m1 + 1.7) * SR), int(off * SR); env[a:b] = low; env[a - r:a] = np.linspace(1, low, r)
    k = int(off * SR); env[k:] = 0; env[k - int(.03 * SR):k] *= np.linspace(1, 0, int(.03 * SR))
    mix += bed * env[:, None] * HUM
    put(fade(cut(morn, 1.62, 3.18), .08, .08), m0 + 1.62)
    if LOOP: put(fade(cut(morn, 1.62, 1.75 + off - starts["again"]), .08, .012), m1 + 1.62)
    thud_m = fade(cut(morn, 9.0, 9.35), .005, .2)
    thud_n = fade(cut(night, 6.4, 6.95), .005, .25); thud_n *= np.abs(thud_m).max() / np.abs(thud_n).max()
    put(thud_n, starts["close0"] + 1.2); put(thud_m, m0 + 9.0)
    for n in "123":
        if "close" + n in starts: put(thud_n, starts["dark" + n] - .04, .8)
    for s in (v for k_, v in starts.items() if k_.startswith("open")): put(fade(thud_n[:int(.12 * SR)], .002, .08), s, 0.3)      # seal, door opening
    man = cut(morn, 1.85, 2.9); rms = lambda x: np.sqrt((x ** 2).mean())
    level = lambda x: x / np.abs(x).max() * rms(man) / rms((x / np.abs(x).max())[np.abs(x / np.abs(x).max()).max(1) > .05]) * 0.9
    op = level(op)
    for n, at in CONTEXT: put(level(load(f"assets/night-{n}.wav")), starts["look"] + at)
    put(op, m0 + 4.2)                                 # the operator, after about a second and a half
    rng = np.random.default_rng(1); n = int(.06 * SR); tt = np.arange(n) / SR               # relay click, stand-in
    c = rng.normal(size=n) * np.exp(-tt * 400) * .5 + np.sin(2 * np.pi * 140 * tt) * np.exp(-tt * 70)
    put(np.stack([c, c], 1), off, 0.2)
    mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); sf.write(out, mix, SR)
    print(f"total {total:.2f}s | man speaks {m0+1.85:.2f} | operator {m0+4.2:.2f}-{m0+4.2+len(op)/SR:.2f} | hum off {off:.2f} | hum {20*np.log10(rms(hum)):.0f} dB, man {20*np.log10(rms(man)):.0f} dB")

starts, total = picture(f"{TMP}/picture.mp4", STEPPED)
sound(starts, total, f"{TMP}/mix.wav")
ff("-i", f"{TMP}/picture.mp4", "-i", f"{TMP}/mix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", OUT)
