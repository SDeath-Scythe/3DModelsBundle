"""Small original tileable textures for the shared materials (numpy + PIL)."""
import numpy as np, os
from PIL import Image
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
R = np.random.default_rng(7)
def tile_noise(n, fx, fy, seed):
    """periodic smooth noise with fx, fy cells across the tile"""
    r = np.random.default_rng(seed); g = r.random((fy, fx))
    x = np.arange(n) / n * fx; y = np.arange(n) / n * fy
    xi, yi = x.astype(int), y.astype(int); s = lambda t: t * t * (3 - 2 * t)
    u, v = s(x - xi)[None], s(y - yi)[:, None]
    a = g[yi % fy][:, xi % fx]; b = g[yi % fy][:, (xi + 1) % fx]
    c = g[(yi + 1) % fy][:, xi % fx]; d = g[(yi + 1) % fy][:, (xi + 1) % fx]
    return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v
def fbm(n, fx, fy, seed, o=4):
    t = sum(tile_noise(n, fx * 2**i, fy * 2**i, seed + i) / 2**i for i in range(o)); return (t - t.min()) / (t.max() - t.min())
def save(a, f, q=90): Image.fromarray(np.clip(a, 0, 255).astype("uint8")).save(os.path.join(O, f), quality=q)
def ramp(t, stops):
    p = [s[0] for s in stops]; c = np.array([s[1] for s in stops], float)
    return np.stack([np.interp(t, p, c[:, i]) for i in range(3)], -1)
def normal(h, k):
    dx = np.roll(h, -1, 1) - np.roll(h, 1, 1); dy = np.roll(h, -1, 0) - np.roll(h, 1, 0)
    v = np.stack([-dx * k, dy * k, np.ones_like(h)], -1); v /= np.linalg.norm(v, axis=-1, keepdims=True); return v * 127.5 + 127.5
def wood(name, stops, seed, n=1024):
    y, x = np.mgrid[0:n, 0:n] / n
    warp = fbm(n, 4, 1, seed, 4)
    rings = 0.5 + 0.5 * np.sin(2 * np.pi * (9 * x + 1.6 * warp))
    fine = tile_noise(n, 256, 4, seed + 20) * .6 + tile_noise(n, 480, 9, seed + 21) * .4
    broad = fbm(n, 7, 1, seed + 30, 3)
    t = .34 * rings + .30 * fine + .36 * broad
    c = ramp(t, stops); pores = (tile_noise(n, 420, 26, seed + 40) > .86) * 14
    save(c - pores[..., None], name + ".jpg"); save(normal(fine * .7 + t * .3, 1.2), name + "_n.jpg", 85)
wood("wood_walnut", [(0.15, (92, 52, 28)), (.5, (133, 80, 45)), (.85, (164, 106, 64))], 3)
wood("wood_orange", [(0.15, (134, 66, 24)), (.5, (170, 92, 38)), (.85, (196, 118, 58))], 60)
# woven linen, tile = 6 cm
n = 512; y, x = np.mgrid[0:n, 0:n] / n * 2 * np.pi; k = 40
w = np.where(np.sin(x * k / 2) * np.sin(y * k / 2) > 0, np.abs(np.sin(x * k / 2)), np.abs(np.sin(y * k / 2)))
save(normal(w + .5 * tile_noise(n, 64, 64, 5), 1.1), "linen_n.jpg", 85)
# velvet pile: short blotchy nap
f = fbm(n, 9, 7, 11, 5); g = tile_noise(n, 200, 200, 12)
save(normal(f * 3 + g * .6, .9), "velvet_n.jpg", 85)
v = 222 + 33 * (f * .75 + g * .25); save(np.repeat(v[..., None], 3, -1), "velvet.jpg")
