"""Full-size clips for the final. Flow's 1080p upscale is crisp but carves a wormy pattern into his shirt, so it is mixed with a plain enlargement of the 720p clip:
half and half, and almost only the plain one on dark blue cloth. Needs ffmpeg, numpy and opencv.
Usage, from this folder: python build-master.py   (reads out/ and out/1080/, writes out/master/, with the sound of the 720p clips)"""
import subprocess, os, numpy as np, cv2
W, H, FPS = 1920, 1080, 24; os.makedirs("out/master", exist_ok=True)
NAMES = ["cut9-shuts", "clip9-shuts-night-r1", "clip10-shuts-morning-r1", "clip11-shuts-evening-r1", "clip12-pull-morning-r1", "clip15-close-howlong-r1", "clip23-evening-r1",
         "clip24-table-tryagain-r1", "clip27-butter-pull-morning-r1", "clip28-standing-evening-r1"]
def frames(p, w, h):
    pipe = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-an", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while len(b := pipe.stdout.read(w * h * 3)) == w * h * 3: yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
for name in NAMES:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"out/{name}.mp4", "-map", "0:v", "-map", "1:a",
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-c:v", "libx264", "-crf", "8", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", f"out/master/{name}.mp4"], stdin=subprocess.PIPE)
    n = 0
    for small, flow in zip(frames(f"out/{name}.mp4", 1280, 720), frames(f"out/1080/{name}.mp4", W, H)):
        plain = cv2.resize(small, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32); s = cv2.GaussianBlur(small, (0, 0), 3).astype(np.float32)
        cloth = np.clip((s[..., 2] - s[..., 0] - 3) / 6, 0, 1) * np.clip((110 - s.max(2)) / 25, 0, 1)
        cloth = cv2.resize(cv2.GaussianBlur(cv2.dilate(cloth, np.ones((5, 5))), (0, 0), 4), (W, H))[..., None]
        k = .5 - .42 * cloth; enc.stdin.write(np.clip(np.round(plain * (1 - k) + flow * k), 0, 255).astype(np.uint8).tobytes()); n += 1
    enc.stdin.close(); assert enc.wait() == 0; print(name, n, "frames")
