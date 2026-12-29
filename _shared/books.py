"""Books: cloth covers with rounded spines, gold lines and cream pages. No titles, so they fit any library."""
from hotelkit import *
import random

CLOTH = {"book_red": "#7a2a24", "book_green": "#2f4a38", "book_blue": "#2b3c56", "book_brown": "#6a4a30", "book_cream": "#cdbf9f", "book_black": "#2a2827"}


def materials():
    return [mat(k, c, .72, normal="linen_n.jpg", nstr=.35) for k, c in CLOTH.items()] + [mat("book_pages", "#e9dfc6", .9), mat("book_gold", "#b08a3e", .35, metal=1)]


PAGES, GOLD = 6, 7


def bm_book(bm, t, h, d, mi, M=None, bands=2, label=False):
    """A standing book. It stands on z = 0, its spine is at y = 0 and looks towards -Y, and x goes from 0 to t."""
    n0 = len(bm.verts); c = .0026; r = min(t * .28, .007)
    out = [(0, d)] + [(t / 2 - t / 2 * math.cos(math.pi * i / 8), r - r * math.sin(math.pi * i / 8)) for i in range(9)] + [(t, d)]
    inn = [(t - c, d), (t - c, r + .002), (c, r + .002), (c, d)]
    bm_prism(bm, out + inn, 0, h, mi, "xy")
    bm_box(bm, (t - 2 * c - .0002, d - r - .008, h - .007), (t / 2, (d + r) / 2 - .0018, h / 2), mi=PAGES)
    zs = [h * .12, h * .86] if bands == 2 else [h * .10, h * .30, h * .70, h * .88] if bands == 4 else [h * .5]
    for z in zs:
        for a_, b_ in ((-.0006, .0006),) if not label else ((-.0010, .0010),):
            p = [(t / 2 - (t / 2 + .0003) * math.cos(math.pi * i / 8), r - (r + .0003) * math.sin(math.pi * i / 8)) for i in range(1, 8)]
            bm_prism(bm, p + [(x, y + .0012) for x, y in p[::-1]], z + a_, z + b_, GOLD, "xy")
    bm.verts.ensure_lookup_table()
    if M is not None:
        for v in bm.verts[n0:]: v.co = M @ v.co


def row(name, x0, x1, y, z, hmax, dmax, root, mats, rnd, fill=1.0, lean=False, parent=None):
    """A row of standing books. Each comes in a small run of the same colour and height, as sets do."""
    bm = bmesh.new(); x = x0; end = x0 + (x1 - x0) * fill
    while True:
        k = rnd.randint(1, 5); mi = rnd.choice((0, 1, 2, 3, 4, 5, 0, 3)); t0 = rnd.uniform(.020, .042); h = min(hmax - .02, rnd.uniform(.70, .97) * hmax); d = min(dmax, h * rnd.uniform(.66, .74)); b = rnd.choice((2, 2, 4, 1))
        done = False
        for _ in range(k):
            t = t0 * rnd.uniform(.85, 1.15)
            if x + t > end: done = True; break
            bm_book(bm, t, h, d, mi, Matrix.Translation((x, y + rnd.uniform(0, .008), z)), b, rnd.random() < .5)
            x += t + .0006
        if done: break
    if lean:
        h, t = hmax * .82, .030; a_ = math.radians(14)                     # the last one leans on the row
        M = Matrix.Translation((x + h * math.sin(a_) + .0010, y + .004, z)) @ Matrix.Rotation(-a_, 4, "Y")
        bm_book(bm, t, h, h * .68, rnd.choice((0, 1, 2)), M, 2)
    from_bm(name, bm, root, mats, smooth=40, uv=.05, parent=parent)
    return x
