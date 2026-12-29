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
    c = ramp(t, stops); pores = np.clip((tile_noise(n, 760, 9, seed + 40) - .72) / .28, 0, 1) * (.4 + .6 * broad) * 16
    save(c - pores[..., None], name + ".jpg"); save(normal(fine * .7 + t * .3, 1.2), name + "_n.jpg", 85)
wood("wood_walnut", [(0.15, (82, 52, 33)), (.5, (121, 79, 50)), (.85, (151, 105, 70))], 3)
wood("wood_orange", [(0.15, (124, 68, 34)), (.5, (160, 95, 50)), (.85, (188, 121, 70))], 60)
# woven linen, tile = 6 cm
n = 512; y, x = np.mgrid[0:n, 0:n] / n * 2 * np.pi; k = 40
w = np.where(np.sin(x * k / 2) * np.sin(y * k / 2) > 0, np.abs(np.sin(x * k / 2)), np.abs(np.sin(y * k / 2)))
save(normal(w + .5 * tile_noise(n, 64, 64, 5), 1.1), "linen_n.jpg", 85)
# velvet pile: short blotchy nap
f = fbm(n, 9, 7, 11, 5); g = tile_noise(n, 200, 200, 12)
save(normal(f * 3 + g * .6, .9), "velvet_n.jpg", 85)
v = 222 + 33 * (f * .75 + g * .25); save(np.repeat(v[..., None], 3, -1), "velvet.jpg")
# rolled wall paint, tile = 40 cm
f = fbm(512, 26, 26, 90, 3)
save(normal(f, 5), "paint_n.jpg", 82)
# agate slice for the canvas prints: our own picture, bands around two centres (4:3)
def agate(name, stops, gold, seed, w=1280, h=960):
    n = 1280; y, x = np.mgrid[0:n, 0:n] / n
    wx = fbm(n, 5, 5, seed, 5) - .5; wy = fbm(n, 5, 5, seed + 9, 5) - .5
    X, Y = x + .34 * wx, y + .34 * wy
    d = np.minimum(np.hypot((X - .36) * 1.0, (Y - .45) * 1.25), np.hypot((X - .92) * 1.3, (Y - .10)) + .16)
    band = d * 9 + .9 * fbm(n, 3, 3, seed + 20, 3)
    t = (band * .33 + .16 * np.sin(band * 6.3) + .05 * np.sin(band * 41 + 6 * fbm(n, 12, 12, seed + 30, 3))) % 1
    c = ramp(np.abs(2 * t - 1), stops)
    vein = np.exp(-((np.abs(((band * 1.02) % 1.7) - .85)) / .028) ** 2) * (.4 + .6 * fbm(n, 20, 20, seed + 40, 3))
    g = ramp(fbm(n, 60, 60, seed + 50, 3), gold); c = c * (1 - vein[..., None]) + g * vein[..., None]
    c *= (.94 + .1 * fbm(n, 90, 90, seed + 60, 2))[..., None]; save(c[:h, :w], name, 88)
agate("art_agate_blue.jpg", [(0, (14, 40, 74)), (.25, (28, 92, 138)), (.5, (92, 160, 190)), (.75, (206, 224, 226)), (1, (244, 240, 230))], [(0, (138, 96, 34)), (.5, (196, 150, 66)), (1, (238, 206, 128))], 140)
# zigzag rug, tile = 32 x 32 cm: raised beige chevrons on a darker ground, knotted rows
n = 1024; y, x = np.mgrid[0:n, 0:n] / n
zig = np.abs(((x * 4) % 1) * 2 - 1) * .5; p = (y * 8 + zig * 2) % 1
line = np.clip((np.abs(p - .5) - .22) / .05, 0, 1)
knot = (.5 + .5 * np.sin(2 * np.pi * x * 96)) * (.5 + .5 * np.sin(2 * np.pi * y * 128)); fz = fbm(n, 30, 30, 160, 4)
c = ramp(line * .85 + .15 * fz, [(0, (168, 150, 126)), (1, (222, 210, 190))]) * (.86 + .14 * knot)[..., None]
save(c, "rug_zigzag.jpg", 88); save(normal(line * 5 + knot * 1.6 + fz * 1.5, .8), "rug_zigzag_n.jpg", 85)
# floor tiles: polished off-white, and speckled grey-pink for corridors. Joints are modelled, not painted
f = fbm(1024, 3, 3, 170, 6); v = np.exp(-(np.abs(fbm(1024, 4, 4, 180, 5) - .5) / .018) ** 2) * fbm(1024, 5, 5, 190, 3)
save(ramp(f, [(0, (226, 222, 214)), (1, (242, 239, 233))]) - v[..., None] * 16, "tile_white.jpg", 88)
s1, s2, s3 = (tile_noise(1024, k, k, 200 + k) for k in (150, 210, 260))
c = ramp(fbm(1024, 6, 6, 205, 4), [(0, (186, 174, 166)), (1, (204, 194, 186))])
for s_, th, col in ((s1, .80, (150, 128, 120)), (s2, .82, (232, 226, 220)), (s3, .86, (104, 98, 98))):
    k = np.clip((s_ - th) / .06, 0, 1)[..., None]; c = c * (1 - k) + np.array(col) * k
save(c, "tile_speckled.jpg", 86)
# dark red-brown marble for borders and skirting, and grey veined marble for walls
def marble(name, base, vein_c, seed, amt, q=88):
    n = 1024; f = fbm(n, 4, 3, seed, 6); r = 0
    for i, (a, w) in enumerate(((4, .020), (7, .013), (12, .010))):
        r = np.maximum(r, np.exp(-(np.abs(fbm(n, a, a, seed + 11 * (i + 1), 5) - .5) / w) ** 2) * (1 - .25 * i))
    r *= .35 + .65 * fbm(n, 5, 5, seed + 70, 3); r = (r * amt)[..., None]
    save(ramp(f, base) * (1 - r) + np.array(vein_c) * r, name, q)
marble("marble_red.jpg", [(0, (74, 34, 30)), (.5, (104, 50, 42)), (1, (138, 76, 62))], (206, 176, 160), 220, .75)
marble("marble_grey.jpg", [(0, (190, 188, 186)), (.5, (216, 214, 211)), (1, (234, 232, 228))], (120, 118, 120), 260, .8)
marble("marble_cream.jpg", [(0, (208, 196, 178)), (.5, (226, 217, 202)), (1, (238, 232, 220))], (142, 108, 78), 300, .7)
# polished dark granite for the outside of buildings, tile = 1 m
s1, s2, s3 = (tile_noise(1024, k, k, 400 + k) for k in (230, 300, 380))
c = ramp(fbm(1024, 9, 9, 405, 5), [(0, (34, 38, 44)), (1, (50, 55, 62))])
for s_, th, col in ((s1, .78, (22, 24, 28)), (s2, .84, (92, 98, 106)), (s3, .90, (136, 140, 146))):
    k = np.clip((s_ - th) / .07, 0, 1)[..., None]; c = c * (1 - k) + np.array(col) * k
save(c, "granite_dark.jpg", 86)
