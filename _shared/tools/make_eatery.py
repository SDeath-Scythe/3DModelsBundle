"""Makes the restaurant's own textures: looped wool, flat rattan weave, limewash, polished concrete and speckled stoneware.
python3 _shared/tools/make_eatery.py   Every picture repeats without a seam."""
import os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
rng = np.random.default_rng(5)
blur = lambda a, s: gaussian_filter(a, s, mode="wrap")
norm = lambda a: (a - a.min()) / (a.max() - a.min())


def clouds(n, sizes=(128, 48, 18, 6), weights=(1, .6, .35, .2)):
    return norm(sum(w * norm(blur(rng.standard_normal((n, n)), s)) for s, w in zip(sizes, weights)))


def save(name, a, q=88):
    Image.fromarray(np.clip(a * 255, 0, 255).astype("uint8")).save(os.path.join(OUT, name), quality=q)


def normal(name, h, k):
    gx, gy = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k, (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * k
    n = np.dstack([-gx, -gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True); save(name, n * .5 + .5, 90)


def tint(v, lo, hi):
    lo, hi = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) / 255 for c in (lo, hi)); return lo + (hi - lo) * v[..., None]


def boucle(n=512):
    """Small curls of yarn: many short arcs drawn over each other."""
    h = np.zeros((n, n)); yy, xx = np.mgrid[-14:15, -14:15]
    for _ in range(5200):
        x, y = rng.integers(0, n, 2); r, t = rng.uniform(4, 8), rng.uniform(0, 6.28); d = np.hypot(xx, yy); a = np.arctan2(yy, xx)
        arc = np.exp(-((d - r) / 1.9) ** 2) * (np.cos(a - t) > -.35) * rng.uniform(.55, 1)
        ix, iy = np.ix_((np.arange(-14, 15) + y) % n, (np.arange(-14, 15) + x) % n); h[ix, iy] = np.maximum(h[ix, iy], arc)
    h = blur(h, .8); normal("boucle_n.jpg", h, 2.0)
    save("boucle.jpg", np.dstack([.965 + .035 * np.clip(norm(h) * 1.5, 0, 1)] * 3), 85)


def rattan(n=512, k=16):
    """Flat synthetic cane, over and under. One tile is k strands wide."""
    c = n / k; y, x = np.mgrid[0:n, 0:n] + .5; i, j = (x // c).astype(int), (y // c).astype(int); u, v = x / c % 1 - .5, y / c % 1 - .5
    over = (i + j) % 2 == 0                                                   # the strand that lies on top here
    a, b = np.where(over, u, v), np.where(over, v, u)                         # across the strand, along the strand
    edge = np.clip((.49 - np.abs(a)) / .10, 0, 1); h = (np.cos(b * np.pi) * .75 + .25) * edge * (1 - .25 * (2 * a) ** 2) - .10 * (np.abs(np.abs(a) - .16) < .03)
    tone = rng.uniform(.72, 1, (k, k)); t = np.where(over, tone[0][i % k], tone[1][j % k]) * (.94 + .12 * clouds(n, (20, 6, 2), (1, .6, .5)))
    col = tint(np.clip(t * (.52 + .48 * np.clip(h, 0, 1)), 0, 1), "#20140d", "#9a7350"); save("rattan.jpg", col); normal("rattan_n.jpg", blur(h, 1.0), 3.2)


def limewash(n=1024):
    a = clouds(n, (150, 60, 24, 9), (1, .9, .55, .25)); s = norm(blur(rng.standard_normal((n, n)), (3, 26)) + blur(rng.standard_normal((n, n)), (24, 4)))
    save("limewash.jpg", tint(np.clip(.5 + (a - .5) * 1.1 + (s - .5) * .28, 0, 1), "#a9a695", "#cfcbbb"))


def concrete(n=1024):
    a = clouds(n, (170, 70, 22, 6), (1, .8, .45, .25)); f = norm(blur(rng.standard_normal((n, n)), .8)); v = .5 + (a - .5) * .8 + (f - .5) * .22
    yy, xx = np.mgrid[0:n, 0:n]; crack = np.zeros((n, n)); m = np.arange(n) / n * 2 * np.pi
    for x0, seed in ((.3, 1), (.82, 2)):                                       # two fine cracks that close on themselves over the edge
        r = np.random.default_rng(seed); p = x0 * n + sum(r.uniform(-1, 1) * 60 / q ** 1.1 * np.sin(q * m + r.uniform(0, 6.3)) for q in range(1, 40))
        d = np.abs((xx - p[:, None] + n / 2) % n - n / 2); crack = np.maximum(crack, np.exp(-(d / 1.1) ** 2) * (.35 + .65 * clouds(n, (40,), (1,))))
    col = tint(np.clip(v, 0, 1), "#96928a", "#c2beb5") * (1 - .38 * crack[..., None]); save("concrete.jpg", col)


def speckle(n=512):
    d = np.zeros((n, n))
    for _ in range(620):
        x, y = rng.integers(0, n, 2); r = rng.uniform(.8, 2.6) * (1.6 if rng.random() < .06 else 1); g = np.arange(-7, 8); yy, xx = np.meshgrid(g, g, indexing="ij")
        ix, iy = np.ix_((g + y) % n, (g + x) % n); d[ix, iy] = np.maximum(d[ix, iy], np.clip(r - np.hypot(xx * rng.uniform(.8, 1.3), yy) + .5, 0, 1) * rng.uniform(.35, 1))
    save("speckle.jpg", tint(np.clip(.90 + .10 * clouds(n) - d * .72, 0, 1), "#3a322b", "#ffffff"), 92)


if __name__ == "__main__":
    for f in (boucle, rattan, limewash, concrete, speckle): f(); print(f.__name__)
