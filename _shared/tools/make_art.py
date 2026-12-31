"""Our own pictures for the framed art in the rooms: dunes, arches, palm leaves, a calm sea and an old town (numpy + PIL).
python3 make_art.py [name ...]   writes _shared/textures/art_NAME.jpg"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def noise(w, h, cell, seed, octaves=4):
    """Soft cloudy noise, about -1 to 1."""
    rs = np.random.RandomState(seed); out = np.zeros((h, w)); amp = 1; tot = 0
    for o in range(octaves):
        c = max(2, cell / 2 ** o); gx, gy = int(w / c) + 3, int(h / c) + 3
        im = Image.fromarray((rs.rand(gy, gx) * 255).astype(np.uint8)).resize((int(gx * c), int(gy * c)), Image.BICUBIC)
        out += amp * (np.asarray(im, float)[:h, :w] / 127.5 - 1); tot += amp; amp *= .55
    return out / tot * 1.6


def paper(a, seed, grain=5, wash=.05):
    """Paint and paper: a little grain and an uneven wash over the flat colors."""
    h, w = a.shape[:2]; rs = np.random.RandomState(seed)
    a = a * (1 + wash * noise(w, h, w / 5, seed)[..., None]) + rs.normal(0, grain, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def grad(h, w, stops):
    t = np.linspace(0, 1, h); c = np.stack([np.interp(t, [s for s, _ in stops], [rgb(k)[i] for _, k in stops]) for i in range(3)], 1)
    return np.repeat(c[:, None], w, 1)


def dunes():
    w, h = 1536, 1024; a = grad(h, w, [(0, "#e7c9a4"), (.32, "#f3dcb8"), (.5, "#f7e6c9"), (1, "#f7e6c9")])
    yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot(xx - 1060, yy - 300)
    a = a + (rgb("#fdf3dc") - a) * np.clip(1 - (r - 96) / 3, 0, 1)[..., None] + (rgb("#fff1d2") - a) * (.35 * np.exp(-((r - 96).clip(0) / 170) ** 1.2))[..., None]
    x = np.arange(w) / w
    ridges = [(.47, .035, 2.1, .3, "#dfb68d", "#e8c7a2"), (.56, .055, 1.5, 1.9, "#c98f66", "#dcae83"), (.67, .080, 1.15, 3.6, "#a9654a", "#cf9068"),
              (.80, .090, .9, 5.2, "#7d4438", "#b26b4c"), (.93, .060, 1.3, 1.0, "#4d2c2e", "#7f463a")]
    for i, (y0, amp, f, p, dark, lit) in enumerate(ridges):
        s = np.sin(x * f * 2 * np.pi + p); crest = y0 - amp * (np.sign(s) * np.abs(s) ** .75) * .8 - amp * .25 * np.sin(x * f * 4.3 + p * 2)
        cy = crest * h; m = np.clip(yy - cy, 0, 1)
        slope = np.gradient(cy); face = np.where(slope < 0, 1, 0).astype(float)
        face = np.asarray(Image.fromarray((np.tile(face, (4, 1)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)[1] / 255
        d = (yy - cy) / h
        lx = xx + d * h * (1.4 if i % 2 else -1.1)                      # the lit side leans away under the crest
        k = np.interp(lx.clip(0, w - 1), np.arange(w), face)
        rip = .05 * np.sin((d * 95 + 2.4 * noise(w, h, 300, 7 + i, 2)) * 2 * np.pi) * np.clip(d * 9, 0, 1)
        c = rgb(dark) + (rgb(lit) - rgb(dark)) * np.clip(k * .85 + .10 + rip, 0, 1)[..., None]
        c = c * (1 + .10 * np.clip(1 - d * 12, 0, 1))[..., None]
        a = a + (c - a) * m[..., None]
    return paper(a, 3, 4, .03)


def arches():
    w, h = 1024, 1536; k = 2; im = Image.new("RGB", (w * k, h * k), "#efe3d0"); d = ImageDraw.Draw(im)
    def arch(cx, base, r, top, c):
        x0, x1 = (cx - r) * k, (cx + r) * k; d.rectangle((x0, (top + r) * k, x1, base * k), fill=c); d.ellipse((x0, top * k, x1, (top + 2 * r) * k), fill=c)
    d.ellipse((620 * k, 150 * k, 880 * k, 410 * k), fill="#d59a55")
    for i, c in enumerate(("#a8583c", "#efe3d0", "#c67a50", "#efe3d0", "#7c3f34", "#d9a77c")): arch(400, 1330, 330 - i * 52, 300 + i * 60, c)
    for i, c in enumerate(("#51606a", "#efe3d0", "#7b8a8d", "#2f3d49")): arch(760, 1330, 190 - i * 42, 760 + i * 50, c)
    d.rectangle((0, 1330 * k, w * k, h * k), fill="#e2cdae"); d.rectangle((0, 1330 * k, w * k, 1338 * k), fill="#7c3f34")
    for i in range(4): d.rectangle((70 * k, (1384 + i * 30) * k, (954 - i * 120) * k, (1390 + i * 30) * k), fill="#c9a983")
    return paper(np.asarray(im.resize((w, h), Image.LANCZOS), float), 5, 5, .06)


def palms():
    """Three sheets side by side: a fan palm, a date palm frond and a banana leaf."""
    w, h, k = 1536, 640, 2; W = w // 3; im = Image.new("RGB", (w * k, h * k), "#f1ebdd"); d = ImageDraw.Draw(im); rs = random.Random(4)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    def leaf(x, y, t, L, wd, c, n=14, bend=0):
        s, e = [], []
        for i in range(n + 1):
            u = i / n; tt = t + bend * u; px = x + math.cos(tt) * L * u; py = y + math.sin(tt) * L * u; q = wd * math.sin(math.pi * u ** .8) ** .9
            s.append((px - math.sin(tt) * q, py + math.cos(tt) * q)); e.append((px + math.sin(tt) * q, py - math.cos(tt) * q))
        d.polygon(P(s + e[::-1]), fill=c); return [(x + math.cos(t + bend * i / n) * L * i / n, y + math.sin(t + bend * i / n) * L * i / n) for i in range(n + 1)]
    G = ("#48604a", "#5c7657", "#7a9069", "#39503f")
    cx, cy = W * .5, h * .50                                           # fan palm
    d.line(P([(cx, cy), (cx + 6, h * .75), (cx - 4, h * .93)]), fill="#6b6a45", width=7 * k)
    for i in range(23):
        t = -math.pi / 2 + (i - 11) * .235; mid = leaf(cx, cy, t, 215 - abs(i - 11) * 5, 12, G[i % 3], bend=.05 * (i - 11) / 11); d.line(P(mid), fill="#d9dcbf", width=k)
    x0 = W * 1.5; stem = [(x0 - 70 + 150 * u ** 1.4, h * .93 - h * .82 * u) for u in [i / 40 for i in range(41)]]            # date palm
    d.line(P(stem), fill="#6b6a45", width=5 * k)
    for i in range(4, 40):
        (x, y), (p, q) = stem[i], stem[i + 1]; t = math.atan2(q - y, p - x); L = 165 * math.sin(math.pi * (.12 + .84 * i / 40)) ** .8
        for s in (-1, 1): leaf(x, y, t + s * (1.05 - .55 * i / 40), L, 6.5, G[(i + (s > 0)) % 4], bend=-s * .25)
    leaf(*stem[38], math.atan2(stem[40][1] - stem[38][1], stem[40][0] - stem[38][0]), 74, 6, G[1])
    x0 = W * 2.5; n = 60; mid = [(x0 + 52 * math.sin(u * 2.1 - .5), h * .93 - h * .84 * u) for u in [i / n for i in range(n + 1)]]             # banana leaf
    for s, c in ((-1, "#5c7657"), (1, "#48604a")):
        e = []
        for i, (x, y) in enumerate(mid[8:]):
            u = i / (n - 8); q = 122 * math.sin(math.pi * u ** .72) ** .8; e.append((x + s * q, y - q * .30))
        d.polygon(P(mid[8:] + e[::-1]), fill=c)
        for i in range(2, n - 9, 2): x, y = mid[8 + i]; d.line(P([(x, y), (x * .06 + e[i][0] * .94, y * .06 + e[i][1] * .94)]), fill="#7f9670" if s < 0 else "#64805d", width=k)
        for u in (.35, .58):
            i = int(u * (n - 8)); d.polygon(P([(e[i][0] + s * 3, e[i][1]), (mid[8 + i][0] * .45 + e[i][0] * .55, mid[8 + i][1] * .45 + e[i][1] * .55), (e[i + 2][0] + s * 3, e[i + 2][1] + 3)]), fill="#f1ebdd")
    d.line(P(mid), fill="#cfd3a5", width=5 * k)
    return paper(np.asarray(im.resize((w, h), Image.LANCZOS), float), 6, 3, .025)


def sea():
    w = h = 1024; a = grad(h, w, [(0, "#c9d6d6"), (.30, "#e4e2d4"), (.43, "#f1d9bd"), (.445, "#7fa3a8"), (.55, "#4d7f8b"), (.74, "#2c5f70"), (.86, "#4f8a8f"), (.93, "#dfd6bf"), (1, "#d9c6a4")])
    yy, xx = np.mgrid[0:h, 0:w] / 1024.; n = noise(w, h, 420, 11); str_ = np.asarray(Image.fromarray(((noise(256, 1024, 60, 12, 5) + 1.6) * 80).clip(0, 255).astype(np.uint8)).resize((2048, 1024), Image.BICUBIC), float)[:, :1024] / 80 - 1.6
    a = a * (1 + (.09 * str_ * np.where(yy > .44, 1, .45))[..., None])                                    # broad flat brush strokes
    for y0, s, c, t in ((.60, 21, "#8db4b5", .5), (.70, 22, "#a9c7c3", .55), (.80, 23, "#e9ece2", .7), (.885, 24, "#ffffff", .95), (.915, 25, "#f6f1e4", .8)):
        y = y0 + .016 * noise(w, 4, 260, s, 3)[1] + .008 * np.sin(np.arange(w) / 90 + s); th = .006 + .006 * (noise(w, 4, 120, s + 9, 3)[1] + .6).clip(0)
        m = np.exp(-((yy - y[None]) / th[None]) ** 2) * t * (.55 + .5 * n).clip(.1, 1); a = a + (rgb(c) - a) * m[..., None]
    g = np.exp(-((xx - .64) / .10) ** 2) * np.clip((yy - .445) * 30, 0, 1) * np.clip((.80 - yy) * 5, 0, 1) * np.clip((str_ - .02) * 3.2, 0, 1); a = a + (rgb("#f7dcb6") - a) * (.5 * g)[..., None]
    return paper(a, 13, 4, .04)


def town():
    """An old town on a hill in ink and three washes, seen from far away."""
    w, h, k = 1536, 768, 2; im = Image.new("RGB", (w * k, h * k), "#f3ecdd"); d = ImageDraw.Draw(im); rs = random.Random(9); INK = "#3a3734"
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.ellipse((1080 * k, 90 * k, 1230 * k, 240 * k), fill="#dd9a63")
    for y, c, s in ((330, "#dfd5c3", 1), (400, "#cfc6b6", 2)): d.polygon(P([(x, y - 60 * math.sin(x / 210 + s) - 30 * math.sin(x / 90 + 2 * s)) for x in range(0, w + 1, 12)] + [(w, h), (0, h)]), fill=c)
    W_ = ("#efe2cb", "#e6cfae", "#dcb994", "#f4ead8", "#d8a987")
    def house(x, y, ww, hh, c):
        d.rectangle((x * k, (y - hh) * k, (x + ww) * k, y * k), fill=c, outline=INK, width=k); d.rectangle(((x + ww * .74) * k, (y - hh) * k + k, (x + ww) * k - k, y * k), fill=tuple(int(v * .86) for v in rgb(c)))
        for i in range(int(ww // 13)): d.rectangle(((x + 3 + i * 13) * k, (y - hh - 5) * k, (x + 9 + i * 13) * k, (y - hh) * k), fill=c, outline=INK, width=k)
        for j in range(int(hh // 34)):
            for i in range(int(ww // 26)):
                if rs.random() < .72:
                    a, b = x + 9 + i * 26, y - hh + 14 + j * 34; d.rectangle((a * k, (b + 4) * k, (a + 8) * k, (b + 16) * k), fill="#6f7f86"); d.pieslice((a * k, b * k, (a + 8) * k, (b + 8) * k), 180, 360, fill="#6f7f86")
    def dome(x, y, r, c="#6f9aa0"):
        d.rectangle(((x - r) * k, (y - r * .4) * k, (x + r) * k, y * k), fill="#efe2cb", outline=INK, width=k)
        q = [(x + r * 1.02 * math.cos(t) * (1 - .10 * math.sin(t) ** 3), y - r * .4 - r * 1.25 * math.sin(t) ** .9) for t in [math.pi * i / 40 for i in range(41)]]; d.polygon(P(q), fill=c, outline=INK); d.line(P([(x, y - r * 1.62), (x, y - r * 2.0)]), fill=INK, width=2 * k)
    def tower(x, y, ww, hh):
        d.rectangle((x * k, (y - hh) * k, (x + ww) * k, y * k), fill="#e6cfae", outline=INK, width=k); d.rectangle(((x - 5) * k, (y - hh * .82) * k, (x + ww + 5) * k, (y - hh * .82 + 9) * k), fill="#dcb994", outline=INK, width=k)
        d.rectangle(((x + 4) * k, (y - hh - 34) * k, (x + ww - 4) * k, (y - hh) * k), fill="#f4ead8", outline=INK, width=k); d.pieslice(((x + 3) * k, (y - hh - 50) * k, (x + ww - 3) * k, (y - hh - 18) * k), 180, 360, fill="#6f9aa0", outline=INK, width=k)
    hill = lambda x: 640 - 190 * math.exp(-((x - 640) / 330) ** 2) - 60 * math.exp(-((x - 1150) / 180) ** 2)
    for row in range(6):
        x = 40 + rs.random() * 40
        while x < w - 90:
            ww = rs.randint(42, 104); y = hill(x + ww / 2) + row * 34 - 40; house(x, y + 40, ww, rs.randint(58, 112), rs.choice(W_)); x += ww * rs.uniform(.82, 1.25)
        if row == 0: dome(655, 425, 58); tower(560, 470, 34, 220); tower(1140, 580, 28, 190)
        if row == 1: dome(420, 560, 34); dome(905, 560, 30, "#d8a987")
    d.polygon(P([(0, 748)] + [(x, 716 + 10 * math.sin(x / 60)) for x in range(0, w + 1, 12)] + [(w, h), (0, h)]), fill="#c9b792")
    for x in (90, 190, 250, 1290, 1370, 1460, 985):                    # palms in front
        y = 730; H = rs.randint(110, 170); d.line(P([(x, y), (x + 7, y - H * .5), (x + 4, y - H)]), fill="#6b4e3a", width=5 * k)
        for i in range(11):
            t = -math.pi + math.pi * i / 10; L = 46; d.line(P([(x + 4 + L * u * math.cos(t), y - H + L * u * math.sin(t) * .7 + 26 * u * u) for u in (0, .25, .5, .75, 1)]), fill="#55694d", width=6 * k)
    return paper(np.asarray(im.resize((w, h), Image.LANCZOS), float), 15, 4, .035)


if __name__ == "__main__":
    for n in sys.argv[1:] or ("dunes", "arches", "palms", "sea", "town"): globals()[n]().save(os.path.join(O, f"art_{n}.jpg"), quality=88); print(n)
