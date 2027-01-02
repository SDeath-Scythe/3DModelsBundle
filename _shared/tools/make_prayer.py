"""Draws the prayer carpet: two prayer places side by side on 1.20 x 1.20 m, our own pattern, with its bump map.   python3 _shared/tools/make_prayer.py"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures"); S = 2048; M = S / 1.2
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
FIELD, DEEP, SAND, RUST, LIGHT = (hx(c) for c in ("#2c5a55", "#1d403d", "#cfae74", "#a0523a", "#e6d8b6"))
im = Image.new("RGB", (S, S), DEEP); d = ImageDraw.Draw(im)
def arch(cx, half, foot, spring, top, n=40):
    """A pointed arch: straight sides and two curves that meet in a point. y runs down the picture, 0 is the front of the row."""
    r = (half ** 2 + (spring - top) ** 2) / (2 * half); a1 = math.asin(min(1, (spring - top) / r)); L = []
    for i in range(n + 1): a = a1 * i / n; L.append((cx - half + r - r * math.cos(a), spring - r * math.sin(a)))
    R = [(2 * cx - x, y) for x, y in L[::-1]]; return [(x * M, y * M) for x, y in [(cx - half, foot)] + L + R + [(cx + half, foot)]]
def line(p, c, w): d.line(p + [p[0]], fill=c, width=int(w * M), joint="curve")
def star(x, y, r, c, k=8, t=.55, turn=0):
    d.polygon([((x + (r if i % 2 == 0 else r * t) * math.sin(math.pi * i / k + turn)) * M, (y - (r if i % 2 == 0 else r * t) * math.cos(math.pi * i / k + turn)) * M) for i in range(2 * k)], fill=c)
for cx in (.3, .9):
    for half, foot, sp, top, c in ((.262, 1.118, .420, .100, SAND), (.252, 1.108, .424, .114, FIELD), (.214, 1.070, .440, .168, SAND), (.209, 1.065, .442, .175, DEEP), (.196, 1.052, .448, .194, FIELD)): d.polygon(arch(cx, half, foot, sp, top), fill=c)
    star(cx, .345, .060, SAND); star(cx, .345, .047, RUST); star(cx, .345, .022, LIGHT, 8, .6)                    # a star where the forehead rests
    for i in range(1, 7): y = .405 + .012 * i * i * .55; star(cx, y, .0085 - .0008 * i, SAND, 4, .45)
    for s in (-1, 1):
        for i, (x, y, r) in enumerate(((.232, .135, .034), (.196, .088, .017), (.262, .205, .017))): star(cx + s * x, y, r, SAND, 8, .5); star(cx + s * x, y, r * .55, RUST, 8, .6)
        for i in range(17): star(cx + s * .233, .475 + .0366 * i, .0095, SAND if i % 2 else RUST, 4, .5)             # a narrow border up both sides
    for i in range(11): star(cx - .183 + .0366 * i, 1.0885, .0095, SAND if i % 2 else RUST, 4, .5)
for y, w, c in ((.020, .006, SAND), (.044, .003, SAND), (1.142, .003, SAND), (1.166, .008, SAND)): d.rectangle([0, (y - w / 2) * M, S, (y + w / 2) * M], fill=c)
for i in range(40): star(.015 + .03 * i, .032, .0062, RUST, 4, .5); star(.015 + .03 * i, 1.154, .0062, RUST, 4, .5)
im = im.filter(ImageFilter.GaussianBlur(1.6)); a = np.asarray(im, float) / 255; r = np.random.default_rng(5)
pile = r.normal(0, 1, (S // 2, S // 2)); pile = np.asarray(Image.fromarray(pile.astype(np.float32)).resize((S, S), Image.BICUBIC)); big = np.asarray(Image.fromarray(r.normal(0, 1, (24, 24)).astype(np.float32)).resize((S, S), Image.BICUBIC))
a = np.clip(a * (1 + .055 * pile + .035 * big)[..., None], 0, 1); Image.fromarray((a * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(os.path.join(T, "prayer_carpet.jpg"), quality=88)
h = a.mean(2) * .5 + pile * .05; h = np.asarray(Image.fromarray(h.astype(np.float32)).resize((1024, 1024), Image.LANCZOS)); gx, gy = np.roll(h, 1, 1) - np.roll(h, -1, 1), np.roll(h, -1, 0) - np.roll(h, 1, 0); n = np.stack([gx * 3, gy * 3, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8)).save(os.path.join(T, "prayer_carpet_n.jpg"), quality=82)
