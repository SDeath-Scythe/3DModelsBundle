"""python3 _shared/tools/make_mosaic.py : small glass mosaic tiles for the spa, 16 x 16 to a picture of 0.40 m, with a normal map."""
import os
import numpy as np
from PIL import Image, ImageFilter
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures"); N, K = 512, 16
r = np.random.default_rng(11)
pal = np.array([(196, 222, 214), (150, 196, 190), (108, 168, 166), (74, 138, 142), (226, 232, 222), (202, 190, 150)], float)
pick = r.choice(6, (K, K), p=(.30, .28, .18, .09, .11, .04)); S = N // K
y, x = np.mgrid[0:N, 0:N]; i, j = y // S, x // S
e = np.minimum.reduce([x % S, S - 1 - x % S, y % S, S - 1 - y % S]).astype(float)          # how far from a tile's edge
inside = np.clip((e - 1.2) / 1.3, 0, 1)
tone = (1 + r.normal(0, .045, (K, K)))[i, j]
fine = np.asarray(Image.fromarray((r.random((N, N)) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(3)), float) / 255 - .5
col = pal[pick][i, j] * tone[..., None] * (1 + fine * .5)[..., None]
img = col * inside[..., None] + np.array((222, 218, 206)) * (1 - inside[..., None])
Image.fromarray(np.clip(img, 0, 255).astype("uint8")).save(os.path.join(T, "mosaic_aqua.jpg"), quality=86)
h = np.clip((e - 1) / 4, 0, 1) ** .6
gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 1.4; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 1.4
t = r.normal(0, .05, (2, K, K)); nx, ny = -gx + t[0][i, j] * inside, gy + t[1][i, j] * inside
n = np.dstack([nx, ny, np.ones_like(nx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
Image.fromarray(((n * .5 + .5) * 255).astype("uint8")).save(os.path.join(T, "mosaic_aqua_n.jpg"), quality=88)
