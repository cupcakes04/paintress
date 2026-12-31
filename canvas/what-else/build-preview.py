"""Preview of the "mid-sentence" scene: stills, the old clips' door and stand-in voices. For judging the story and timing
only; it is not footage for the film. Needs ffmpeg, numpy, soundfile.
Usage, from this folder: python build-preview.py <temp folder> <output.mp4>"""
import subprocess, sys, numpy as np, soundfile as sf
TMP, OUT = sys.argv[1:3]; SR = 48000
N, M = "out/clip1-night-r1.mp4", "out/clip2-morning-r1.mp4"
SN = "assets/still-night-b.jpg"
EVE = "colorchannelmixer=rr=.92:gg=.68:bb=.48,"
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
# (name, source, start, end, reversed, speed, poses per second, grade); a still or black uses end - start as its length
SEG = [("dark0", "black", 0, 1.0, 0, 1, 24, ""),
       ("openN", N, 5.2, 6.45, 1, 1, 8, ""), ("reachN", N, 4.2, 5.2, 1, 2, 8, ""),
       ("night", SN, 0, 4.7, 0, 1, 24, ""),                       # "You there?" "I'm here." "We need milk..."
       ("letgo", N, 4.2, 5.2, 0, 2, 8, ""), ("closeN", N, 5.2, 6.5, 0, 1, 8, ""),   # the door drifts shut while he talks
       ("dark1", "black", 0, .8, 0, 1, 24, ""),
       ("openM", M, 7.25, 9.0, 1, 1.3, 8, ""),
       ("ask", M, 0, 1.75, 0, 1, 8, ""), ("line", M, 1.75, 3.0, 0, 1, 12, ""), ("wait", M, 3.0, 9.2, 0, 1, 8, ""),
       ("dark2", "black", 0, .9, 0, 1, 24, ""),
       ("openE", M, 7.25, 9.0, 1, 1.3, 8, EVE), ("pause", M, 1.0, 1.75, 0, 1, 8, EVE), ("again", M, 1.75, 2.93, 0, 1, 12, EVE),
       ("end", "black", 0, 2.0, 0, 1, 24, "")]
at, t, names = {}, 0.0, []
for i, (name, src, a, b, rev, sp, hold, grade) in enumerate(SEG):
    p = f"{TMP}/pv{i}.mp4"; n = round((b - a) / sp * 24); at[name] = t; t += n / 24; names.append(f"file 'pv{i}.mp4'\n")
    enc = ["-frames:v", str(n), "-r", "24", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", p]
    if src == "black": ff("-f", "lavfi", "-i", "color=black:s=1280x720:r=24", *enc)
    elif src.endswith(".jpg"): ff("-loop", "1", "-r", "24", "-i", src, "-vf", "scale=1280:720:out_range=tv,setsar=1", *enc)
    else: ff("-i", src, "-an", "-vf", f"trim={a}:{b},setpts=PTS-STARTPTS," + ("reverse,setpts=PTS-STARTPTS," if rev else "")
             + f"setpts=PTS/{sp},fps={hold},fps=24,{grade}tpad=stop_mode=clone:stop=24,setsar=1", *enc)
open(f"{TMP}/pv.txt", "w").write("".join(names)); total = t
ff("-f", "concat", "-safe", "0", "-i", f"{TMP}/pv.txt", "-c", "copy", f"{TMP}/pv.mp4")

def load(src):
    ff("-i", src, "-ac", "2", "-ar", str(SR), f"{TMP}/pv.wav"); return sf.read(f"{TMP}/pv.wav")[0]
def fade(x, i, o):
    x = x.copy(); i, o = int(i * SR), int(o * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def voice(name, loud=.075):                                     # trim silence, match loudness
    x = load(f"assets/{name}.wav"); on = np.where(np.abs(x).max(1) > .03 * np.abs(x).max())[0]; x = x[on[0]:on[-1] + 1]
    return fade(x * loud / np.sqrt((x ** 2).mean()), .005, .012)
mix = np.zeros((int(total * SR) + SR, 2))
def put(x, s, g=1.0): i = int(s * SR); mix[i:i + len(x)] += x * g; return s + len(x) / SR
night, morn = load(N), load(M)
hum = morn[int(3.3 * SR):int(7.0 * SR)]; s = 0.0; stop = at["end"]
while s < stop: put(fade(hum, .4, .4)[:int((stop - s) * SR)], s, 2.0); s += len(hum) / SR - .4
thud = fade(night[int(6.4 * SR):int(6.95 * SR)], .005, .25); thud *= .25 / np.abs(thud).max()
for k in ("dark1", "dark2"): put(thud, at[k] - .05)
for k in ("openN", "openM", "openE"): put(fade(thud[:int(.12 * SR)], .002, .08), at[k], .4)
log = {}
def say(n, s, x=None): x = voice(n) if x is None else x; log[n + f"@{s:.2f}"] = round(put(x, s), 2)
say("p-there", at["night"] + .5); say("p-here", at["night"] + 1.9)
lst = voice("p-list"); say("p-list", at["dark1"] + .02 - len(lst) / SR, lst)     # ends as the dark lands
say("p-eggs", at["openM"] + .75)
off = voice("p-off"); say("p-off", at["line"] + .1, off)
say("operator-everytime", at["wait"] + 1.4)
say("p-off", at["end"] + .0 - len(off) / SR, off)                 # dark on "off"
mix = mix[:int(total * SR)]; mix *= min(1, .89 / np.abs(mix).max()); sf.write(f"{TMP}/pvmix.wav", mix, SR)
ff("-i", f"{TMP}/pv.mp4", "-i", f"{TMP}/pvmix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", OUT)
print({k: round(v, 2) for k, v in at.items()}, "total", round(total, 2)); print(log)
