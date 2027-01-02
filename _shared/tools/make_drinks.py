"""Three pictures for the table: a leaf in milk foam, milk that runs into coffee, and the crumb of toasted bread. Run: python3 make_drinks.py"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")


def latte(n=512):
    """Coffee seen from above with a leaf poured in milk foam. The picture is the whole round surface."""
    k = 4; N = n * k; im = Image.new("L", (N, N), 0); d = ImageDraw.Draw(im); C = N / 2; P = lambda x, y: (C + x * C, C - y * C); T = np.linspace(0, 2 * np.pi, 120)
    def blob(y, w, h, v):                                            # a round drop of milk, pushed in at the top by the next one
        d.polygon([P(w * np.cos(t), y + h * np.sin(t) * (1 if np.sin(t) < 0 else .8) - .10 * h * np.exp(-(np.cos(t) / .3) ** 2) * (np.sin(t) > 0)) for t in T], fill=v)
    blob(-.20, .60, .46, 255)
    for i in range(5):                                               # each pour pushes the last one out into a curved band
        y = -.14 + .125 * i; w = .575 - .062 * i - .012 * i * i; h = .36 - .030 * i; blob(y, w, h, 0); blob(y + .040, w - .030, h - .006, 255)
    blob(.475, .250, .150, 0); h = [(.0150 * 16 * np.sin(t) ** 3, .53 + .0150 * (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))) for t in T]; d.polygon([P(*p) for p in h], fill=255)
    m = np.asarray(im.filter(ImageFilter.GaussianBlur(k * 3.2)).resize((n, n), Image.LANCZOS), float)[..., None] / 255
    y, x = np.mgrid[0:n, 0:n] / (n / 2) - 1; r = np.hypot(x, y); rim = np.clip((r - .80) / .17, 0, 1)[..., None]; rnd = np.random.default_rng(3)
    grain = np.asarray(Image.fromarray((rnd.random((n // 3, n // 3)) * 255).astype("uint8")).resize((n, n), Image.BICUBIC), float)[..., None] / 255 - .5
    base = np.array([168, 104, 52.]) * (1 - rim) + np.array([112, 62, 28.]) * rim; ramp = np.array([212, 164, 108.])                                # light brown where milk and coffee meet
    c = np.where(m < .5, base + (ramp - base) * m * 2, ramp + (np.array([246, 232, 208.]) - ramp) * (m * 2 - 1)) + grain * 9
    Image.fromarray(np.clip(c, 0, 255).astype("uint8")).save(os.path.join(OUT, "latte_leaf.jpg"), quality=88)


def iced(n=512):
    """Milk below and coffee above with the two running into each other: wraps round a glass once, bottom of the glass at the bottom."""
    y, x = np.mgrid[0:n, 0:n] / n; t = x * 2 * np.pi; h = 1 - y
    w = .46 + .075 * np.sin(2 * t + 1) + .05 * np.sin(5 * t + 2.2 + 3 * h) + .030 * np.sin(9 * t + 5 * h * 3) + .05 * np.sin(3 * t + 14 * h)
    m = 1 / (1 + np.exp((h - w) * 15)); m = np.clip(m + .10 * np.sin(4 * t + 22 * h + 2 * np.sin(3 * t)) * np.exp(-((h - w) / .16) ** 2), 0, 1)[..., None]
    Image.fromarray((np.array([238, 219, 190.]) * m + np.array([98, 52, 24.]) * (1 - m)).astype("uint8")).save(os.path.join(OUT, "coffee_milk.jpg"), quality=88)


def crumb(n=512):
    """Toasted bread from above: a pale crumb with small holes and brown patches. Runs on at its edges."""
    rnd = np.random.default_rng(8); y, x = np.mgrid[0:n, 0:n]
    def cloud(f):
        q = np.pad(rnd.random((f, f)), 2, mode="wrap"); a = np.asarray(Image.fromarray((q * 255).astype("uint8")).resize((n * (f + 4) // f, n * (f + 4) // f), Image.BICUBIC), float) / 255; o = 2 * n // f; return a[o:o + n, o:o + n]
    brown = np.clip(cloud(5) * .5 + cloud(11) * .3 + cloud(37) * .3 - .42, 0, 1) * 1.5; h = np.ones((n, n))
    for _ in range(620):
        cx, cy = rnd.random(2) * n; r = 1.2 + rnd.gamma(1.4, 1.5); e = rnd.uniform(.5, 1); dx, dy = (x - cx + n / 2) % n - n / 2, (y - cy + n / 2) % n - n / 2; h -= np.clip(1.15 - np.hypot(dx, dy / e) / r, 0, 1) * .28
    c = (np.array([250, 234, 200.]) * (1 - np.clip(brown, 0, 1)[..., None]) + np.array([196, 134, 72.]) * np.clip(brown, 0, 1)[..., None]) * np.clip(h, .55, 1)[..., None] + (cloud(128)[..., None] - .5) * 16
    Image.fromarray(np.clip(c, 0, 255).astype("uint8")).save(os.path.join(OUT, "bread_crumb.jpg"), quality=86)


latte(); iced(); crumb()
