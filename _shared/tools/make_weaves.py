"""Woven panel pictures for the wall hangings (numpy + PIL). Our own pattern, drawn knot by knot on a grid."""
import numpy as np, os
from PIL import Image
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
N, PX = 128, 8                                             # knots along one side, pixels per knot
j, i = np.mgrid[0:N, 0:N]
x, y = np.abs(i - (N - 1) / 2), np.abs(j - (N - 1) / 2)    # mirrored both ways
edge = np.minimum(np.minimum(i, N - 1 - i), np.minimum(j, N - 1 - j))
along = np.where(np.minimum(i, N - 1 - i) < np.minimum(j, N - 1 - j), y, x)


def diamond():
    """cream and pink ground, red lines: stepped diamonds in a square field"""
    c = np.zeros((N, N), int)                              # 0 ground, 1 light, 2 dark, 3 warm
    # the panel hangs on its corner, so a diamond in the panel is a square on the wall
    d, q = x + y, np.maximum(x, y)
    c[edge >= 18] = 1
    c[q < 41] = 3; c[(q < 38) & (q >= 36)] = 0
    c[(q < 36) & ((x.astype(int) // 3 + y.astype(int) // 3) % 4 == 0) & (q > 25)] = 1
    c[d < 34] = 2; c[d < 32] = 1; c[d < 25] = 0; c[d < 19] = 1; c[d < 13] = 3; c[d < 9] = 0; c[d < 4] = 1
    # hooks standing out from the middle diamond
    for a, b in ((x, y), (y, x)):
        c[(b < 2) & (a > 33) & (a < 40)] = 0
        c[(np.abs(b - 5) < 1.6) & (a > 30) & (a < 36)] = 0
        c[(b < 6) & (np.abs(a - 31) < 1.1)] = 0
    # a small stepped flower in each corner of the field
    fx, fy = np.abs(x - 41), np.abs(y - 41); f = np.floor(fx / 2) + np.floor(fy / 2)
    k = (edge >= 18) & (x > 30) & (y > 30)
    c[k & (f < 5)] = 0; c[k & (f < 4)] = 1; c[k & (f < 2)] = 0
    # borders, outside in: plain, teeth, stripe, a row of small diamonds, stripe
    a_ = along.astype(int)
    c[edge < 3] = 0
    m = (edge >= 3) & (edge < 8); c[m] = 1; c[m & (np.abs(a_ % 8 - 3.5) * 1.25 < (8 - edge))] = 3
    c[(edge >= 8) & (edge < 9)] = 0
    m = (edge >= 9) & (edge < 17); c[m] = 1
    w = np.abs(a_ % 12 - 5.5) + np.abs(edge - 12.5); c[m & (w < 5)] = 3; c[m & (w < 3)] = 0
    c[(edge >= 17) & (edge < 18)] = 0
    return c


def medallion():
    """plain dark ground with one round medallion"""
    c = np.zeros((N, N), int)
    r = np.hypot(x, y); t = np.arctan2(y, x)
    c[(edge >= 3) & (edge < 5)] = 3; c[(edge >= 8) & (edge < 9)] = 1
    pet = 1.6 * np.cos(16 * t)                             # a scalloped rim
    c[r < 45 + pet] = 1; c[r < 43 + pet] = 2; c[(np.abs(r - 37) < 2.6) & (np.cos(16 * t) > .25)] = 3
    c[r < 31] = 3; c[r < 29] = 1
    star = np.maximum(np.maximum(x, y), (x + y) * .74)      # eight points in the middle
    c[(star < 19) & ((x + y) < 25)] = 3; c[star < 14] = 2; c[(x + y) < 13] = 1; c[(x + y) < 7] = 3; c[(x + y) < 3] = 1
    k = (np.abs(x - 47) + np.abs(y - 47)); c[k < 7] = 3; c[k < 5] = 0; c[k < 3] = 1   # a small diamond near each corner
    return c


def weave(name, c, ground, light, dark, warm, seed):
    r = np.random.default_rng(seed)
    pal = np.array([ground, light, dark, warm], float)[c]
    pal *= (1 + r.normal(0, .035, (N, N)))[..., None] * (1 + np.repeat(r.normal(0, .030, (N, 1)), N, 1))[..., None]   # each row dyed a little differently
    big = pal.repeat(PX, 0).repeat(PX, 1)
    t = (np.arange(N * PX) + .5) / PX
    row = np.abs(np.sin(np.pi * t))[:, None]               # rounded thread across each row
    tw = .5 + .5 * np.sin(2 * np.pi * (t[None, :] * 1 + t[:, None] * .5))
    h = row ** .6 * (.75 + .25 * tw)
    big *= (.70 + .34 * h)[..., None]
    Image.fromarray(np.clip(big, 0, 255).astype("uint8")).save(os.path.join(O, name), quality=88)
    return h


h = weave("weave_red.jpg", diamond(), (150, 48, 48), (232, 216, 190), (84, 34, 36), (214, 156, 142), 5)
weave("weave_brown.jpg", medallion(), (78, 52, 38), (214, 194, 160), (36, 27, 24), (150, 110, 74), 6)
dx = np.roll(h, -1, 1) - np.roll(h, 1, 1); dy = np.roll(h, -1, 0) - np.roll(h, 1, 0)
v = np.stack([-dx * 1.3, dy * 1.3, np.ones_like(h)], -1); v /= np.linalg.norm(v, axis=-1, keepdims=True)
Image.fromarray((v * 127.5 + 127.5).astype("uint8")).save(os.path.join(O, "weave_n.jpg"), quality=85)
