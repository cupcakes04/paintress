"""Cuts the food out of the edited stills, as see-through layers that build-film.py lays over the footage. The camera never moves and the shelf is in front of
him, so one still layer is enough. Needs numpy and opencv. Usage, from this folder: python build-shelf.py <morning frame> <evening frame>
(the first frames of clip 10 and clip 11, in the size of the film). Writes assets/shelf-morning.png and assets/shelf-evening.png."""
import sys, numpy as np, cv2
MB, EG = "assets/still-shelf-milk-bread.jpg", "assets/still-shelf-eggs.jpg"
base = dict(morning=cv2.imread(sys.argv[1]), evening=cv2.imread(sys.argv[2])); H, W = base["morning"].shape[:2]; k = W / 1280
# where each thing is, in pixels of a 1280 wide picture: left, top, right, bottom
BOX = dict(milk=None, bread=(638, 554, 822, 693), eggs=(138, 538, 323, 713))
# the bottle is see-through, so it is traced by hand (pixels / 8, from 500, 475)
BOTTLE = [(400,64),(480,70),(550,84),(592,115),(612,165),(612,190),(602,215),(600,245),(584,275),(584,320),(604,380),(640,460),(684,540),(708,610),(719,680),(721,800),(721,960),
          (721,1120),(721,1290),(712,1350),(690,1400),(650,1445),(590,1480),(510,1505),(410,1514),(310,1503),(230,1480),(165,1440),(130,1385),(112,1320),(107,1200),(108,1080),(103,900),
          (99,740),(104,650),(122,570),(152,500),(190,430),(218,370),(226,320),(226,275),(208,245),(205,215),(192,190),(196,155),(210,115),(250,84),(320,68)]
def fitted(path):                                                # lines the still up with the footage
    x = cv2.resize(cv2.imread(path), (W, H), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); g = lambda y: cv2.cvtColor(y, cv2.COLOR_BGR2GRAY)
    m = np.full((H, W), 255, np.uint8); m[int(H * .64):] = 0
    cc, A = cv2.findTransformECC(g(base["morning"]), g(x), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, (3, 200, 1e-6), m, 5)
    print(path, "match", round(cc, 4), A.round(3).tolist()); return cv2.warpAffine(x, A, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def outline(x, box):
    m = np.zeros((H, W), np.uint8)
    if box is None:
        p = np.array([((500 + a / 8) * k, (475 + b / 8) * k) for a, b in BOTTLE])
        cv2.fillPoly(m, [np.round(p * 16).astype(np.int32)], 1, cv2.LINE_8, 4); return cv2.GaussianBlur(m.astype(np.float32), (0, 0), .9 * k)
    l, t, r, b = (int(v * k) for v in box)
    cv2.grabCut(x, m, (l, t, r - l, b - t), np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_RECT); m = np.isin(m, (1, 3)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
    m[:] = 0; cv2.drawContours(m, [c], -1, 1, -1); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5))); return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.1 * k)
one, two = fitted(MB), fitted(EG); masks = {n: outline(two if n == "eggs" else one, b) for n, b in BOX.items()}
for scene, things in dict(morning=("milk", "bread"), evening=("milk", "bread", "eggs")).items():
    a = np.zeros((H, W), np.float32); pic = one.astype(np.float32)
    for n in things:
        a = np.maximum(a, masks[n])
        if n == "eggs": e = masks[n][..., None] > .001; pic = np.where(e, two, pic)
    t, b, l, r = (int(v * k) for v in (590, 660, 850, 985))      # the bowl is in both: its colour sets the light
    gain = base[scene][t:b, l:r].reshape(-1, 3).mean(0) / one[t:b, l:r].reshape(-1, 3).mean(0); print(scene, "light", gain.round(3))
    cv2.imwrite(f"assets/shelf-{scene}.png", np.dstack([np.clip(pic * gain, 0, 255), a * 255]).round().astype(np.uint8))
    cv2.imwrite(f"{sys.argv[1]}.{scene}.jpg", base[scene] * (1 - a[..., None]) + np.clip(pic * gain, 0, 255) * a[..., None])
