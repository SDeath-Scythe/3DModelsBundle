"""Original star patterns for the courtyard: cut-tile mosaic for wall and floor, and carved plaster.
Each is one repeat of an octagon-and-square grid with a star drawn in every octagon and square."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
N = 2048; OUT = 1024; S2 = math.sqrt(2)
A = 1 / (1 + S2)                                   # side of the octagon when the repeat is 1
def meet(p, d, q, e):
    k = d[0] * e[1] - d[1] * e[0]; t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / k; return (p[0] + d[0] * t, p[1] + d[1] * t)
def turn(v, a): c, s = math.cos(a), math.sin(a); return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)
def star(poly, deg):
    """points of the star whose rays leave each side of poly at this angle: side middle, inner corner, side middle ..."""
    n = len(poly); a = math.radians(deg); out = []; mids = []
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]; mids.append((((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (q[0] - p[0], q[1] - p[1])))
    for i in range(n):
        (m, d), (m2, d2) = mids[i], mids[(i + 1) % n]; out += [m, meet(m, turn(d, a), m2, turn((-d2[0], -d2[1]), -a))]
    return out
def ngon(c, r, n, a0): return [(c[0] + r * math.cos(a0 + 2 * math.pi * i / n), c[1] + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]
def starry(c, r, k, n, a0): return [(c[0] + (r if i % 2 == 0 else k) * math.cos(a0 + math.pi * i / n), c[1] + (r if i % 2 == 0 else k) * math.sin(a0 + math.pi * i / n)) for i in range(2 * n)]
OCT = ngon((.5, .5), A / 2 / math.sin(math.pi / 8), 8, math.pi / 8)[:]
SQ = ngon((0, 0), A / S2, 4, 0)
class Sheet:
    def __init__(s): s.im = Image.new("I", (N, N), 0); s.d = ImageDraw.Draw(s.im); s.kind = [0]; s.seg = set()
    def add(s, pts, kind):
        s.kind.append(kind); i = len(s.kind) - 1; s.seg |= {tuple(sorted(((round(a[0], 5), round(a[1], 5)), (round(b[0], 5), round(b[1], 5))))) for a, b in zip(pts, pts[1:] + pts[:1])}
        for ox in (-1, 0, 1):
            for oy in (-1, 0, 1): s.d.polygon([((x + ox) * N, (y + oy) * N) for x, y in pts], fill=i)
    def dist(s):
        """how far every point is from the nearest line, in repeats"""
        y, x = ((np.mgrid[0:OUT, 0:OUT] + .5) / OUT).astype("float32"); d = np.full((OUT, OUT), 9, "float32")
        for (ax, ay), (bx, by) in s.seg:
            for ox in (-1, 0, 1):
                for oy in (-1, 0, 1):
                    x0, x1, y0, y1 = min(ax, bx) + ox, max(ax, bx) + ox, min(ay, by) + oy, max(ay, by) + oy
                    if x1 < -.05 or x0 > 1.05 or y1 < -.05 or y0 > 1.05: continue
                    vx, vy = bx - ax, by - ay; px, py = x - ax - ox, y - ay - oy; t = np.clip((px * vx + py * vy) / max(vx * vx + vy * vy, 1e-12), 0, 1); d = np.minimum(d, np.hypot(px - vx * t, py - vy * t))
        return np.array(Image.fromarray(d).resize((N, N), Image.BILINEAR))
    def ids(s): return np.array(s.im), np.array(s.kind)
def edges(ids, w):
    e = np.zeros(ids.shape, bool)
    for ax in (0, 1): e |= ids != np.roll(ids, 1, ax)
    im = Image.fromarray(np.tile(e, (3, 3))[N - 64:2 * N + 64, N - 64:2 * N + 64].astype("uint8") * 255)
    return np.array(im.filter(ImageFilter.MaxFilter(w | 1)).filter(ImageFilter.GaussianBlur(1.6)))[64:-64, 64:-64] / 255.
def small(a): return np.array(Image.fromarray(np.clip(a, 0, 255).astype("uint8")).resize((OUT, OUT), Image.LANCZOS))
def save(a, f, q=88): Image.fromarray(small(a)).save(os.path.join(O, f), quality=q)
def blur(h, r):
    k = np.fft.fftfreq(N) * N; g = np.exp(-2 * (math.pi * r / N) ** 2 * (k[:, None] ** 2 + k[None] ** 2)); return np.real(np.fft.ifft2(np.fft.fft2(h) * g))
def normal(h, k, tilt=None):
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
    if tilt is not None: dx = dx + tilt[0]; dy = dy + tilt[1]
    v = np.stack([-dx, dy, np.ones_like(h)], -1); return v / np.linalg.norm(v, axis=-1, keepdims=True) * 127.5 + 127.5
def tiles(sh, col, name, seed, grout=(226, 218, 202), w=11, spread=.12):
    ids, kind = sh.ids(); r = np.random.default_rng(seed); n = len(kind)
    c = np.array([col[k] for k in kind], float) * (1 + spread * (r.random(n) * 2 - 1))[:, None] + r.normal(0, 3, (n, 3))
    f = blur(r.normal(0, 1, (N, N)), 26); f = f / f.std(); g = blur(r.normal(0, 1, (N, N)), 5); g = g / g.std()
    e = edges(ids, w)[..., None]; px = c[ids] * (1 + .045 * f + .02 * g)[..., None]
    save(px * (1 - e) + np.array(grout) * (1 - .06 * np.abs(g))[..., None] * e, name + ".jpg")
    t = r.normal(0, .035, (2, n)); save(normal(-blur(e[..., 0], 3) * 2.2, 1.0, (t[0][ids] * (1 - e[..., 0]), t[1][ids] * (1 - e[..., 0]))), name + "_n.jpg", 88)
def pieces(sh, deg, ring=True):
    """lay one repeat; kinds: 1 field, 2 square star, 3 points of the big star, 4 inner star, 5 petals, 6 middle, 7 square middle"""
    for P in (OCT, SQ):
        n = len(P); st = star(P, deg)
        for i in range(n): sh.add([P[(i + 1) % n], st[2 * i + 2 if 2 * i + 2 < 2 * n else 0], st[2 * i + 1], st[2 * i]], 1)
        if P is OCT:
            c = (.5, .5); q = [st[2 * i + 1] for i in range(8)]; ri = math.dist(c, q[0]); aq = math.atan2(q[0][1] - .5, q[0][0] - .5)
            for i in range(8): sh.add([q[i - 1], st[2 * i], q[i]], 3)
            sh.add(q, 5)
            k = ri * math.cos(math.pi / 8)
            for i in range(8):                       # a kite from every inner corner towards the middle
                a = aq + i * math.pi / 4; R = lambda r, b: (.5 + r * math.cos(b), .5 + r * math.sin(b))
                sh.add([R(ri, a), R(ri * .66, a + .30), R(ri * .40, a), R(ri * .66, a - .30)], 4)
            sh.add(starry(c, ri * .46, ri * .30, 8, aq + math.pi / 8), 6); sh.add(ngon(c, ri * .15, 8, aq), 1)
        else: sh.add(st, 2); sh.add(starry((0, 0), math.dist((0, 0), st[1]) * .62, math.dist((0, 0), st[1]) * .40, 4, math.atan2(st[1][1], st[1][0])), 7)
if __name__ == "__main__":
    BLUE, SKY, GREEN, WHITE, OCHRE, BLACK, BRICK = (28, 62, 128), (74, 136, 176), (34, 112, 88), (232, 226, 210), (206, 146, 52), (38, 38, 44), (156, 74, 48)
    s = Sheet(); pieces(s, 67.5); tiles(s, {0: WHITE, 1: WHITE, 2: GREEN, 3: BLUE, 4: OCHRE, 5: SKY, 6: BLUE, 7: WHITE}, "zellige_wall", 5)
    s = Sheet(); pieces(s, 56); tiles(s, {0: WHITE, 1: (222, 208, 182), 2: BLACK, 3: GREEN, 4: (222, 208, 182), 5: BRICK, 6: GREEN, 7: (222, 208, 182)}, "zellige_floor", 8, w=9, grout=(196, 184, 164))
    # carved plaster: the same star net as raised bands, with leaves cut in the ground between them
    s = Sheet(); pieces(s, 67.5); D = s.dist() * N; y, x = np.mgrid[0:N, 0:N] / N
    near = lambda w: np.clip((w / 2 - D) / 5 + .5, 0, 1)
    band = near(26) * (1 - .6 * near(7)); ring = near(70) - near(52); isle = 1 - near(96); a = np.arctan2(y - .5, x - .5); r = np.hypot(x - .5, y - .5)
    leaf = .5 + .5 * np.cos(D / 34 * 2 * np.pi); h = blur(band + .55 * ring + isle * (.35 + .4 * leaf), 2.5); deep = np.clip(blur(h, 16) - h, 0, 1)
    base = np.array((238, 229, 212)); save(base * (.85 + .17 * np.clip(h, 0, 1) - .28 * deep)[..., None], "plaster_carved.jpg"); save(normal(h, 11), "plaster_carved_n.jpg", 90)
