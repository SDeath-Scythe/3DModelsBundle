"""Pictures for printed things: the map on the globe, a newspaper page and a book page (numpy + PIL).
The map needs land-50m.json from the npm package world-atlas (Natural Earth, public domain): python3 make_prints.py path/to/land-50m.json
The newspaper is made up, with bars where the small text would be."""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf"


def globe(path):
    t = json.load(open(path)); (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0; r = []
        for dx, dy in a: x += dx; y += dy; r.append((x * sx + tx, y * sy + ty))
        arcs.append(r)
    def ring(ids):
        out = []
        for i in ids:
            r = arcs[i] if i >= 0 else arcs[~i][::-1]
            out += r[1:] if out else r
        return out
    W, H, k = 2048, 1024, 2
    P = lambda r: [((x + 180) / 360 * W * k, (90 - y) / 180 * H * k) for x, y in r]
    land = Image.new("L", (W * k, H * k), 0); d = ImageDraw.Draw(land)
    for g in t["objects"]["land"]["geometries"]:
        for poly in (g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]):
            for i, r in enumerate(poly):
                q = ring(r); u = [q[0]]
                for x, y in q[1:]: u.append((x - 360 * round((x - u[-1][0]) / 360), y))       # no jumps where the map ends
                if abs(u[-1][0] - u[0][0]) > 300: u += [(u[-1][0], -90), (u[0][0], -90)]       # Antarctica
                for o in (-360, 0, 360): d.polygon(P([(x + o, y) for x, y in u]), fill=0 if i else 255)
    land = land.resize((W, H), Image.LANCZOS); m = np.asarray(land) / 255.
    near = np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(5))) / 255.
    rng = np.random.default_rng(2)
    cloud = np.asarray(Image.fromarray((rng.random((32, 64)) * 255).astype("uint8")).resize((W, H), Image.BICUBIC)) / 255. - .5
    sea = np.array([126, 158, 158.]) + near[..., None] * np.array([46, 34, 22.])
    lat = np.abs(np.linspace(90, -90, H))[:, None, None]
    warm = np.array([222, 200, 150.]); cool = np.array([236, 230, 212.])
    ld = warm + (cool - warm) * np.clip((lat - 50) / 25, 0, 1) + cloud[..., None] * np.array([26, 30, 40.])
    im = sea * (1 - m[..., None]) + ld * m[..., None]
    gy, gx = np.gradient(m); coast = np.clip(np.hypot(gx, gy) * 1.6, 0, 1)[..., None]
    im = im * (1 - coast * .55) + np.array([92, 70, 44.]) * coast * .55
    g = Image.fromarray(np.clip(im, 0, 255).astype("uint8")); d = ImageDraw.Draw(g, "RGBA")
    for lo in range(0, 360, 15): d.line([(lo / 360 * W, 0), (lo / 360 * W, H)], fill=(80, 66, 44, 60), width=1)
    for la in range(-75, 90, 15): d.line([(0, (90 - la) / 180 * H), (W, (90 - la) / 180 * H)], fill=(80, 66, 44, 170 if la == 0 else 60), width=2 if la == 0 else 1)
    g.save(os.path.join(O, "map_world.jpg"), quality=88)


def bars(d, x, y, w, n, lh, col, rnd, h):
    for i in range(n):
        q = w * (rnd.uniform(.45, .8) if i % 9 == 8 or i == n - 1 else 1); u = x + (w * .06 if i % 9 == 0 else 0)
        while u < x + q - 3:                                      # words
            l = min(rnd.uniform(.05, .17) * w, x + q - u); d.rectangle([u, y + i * lh, u + l, y + i * lh + h], fill=col); u += l + w * .022


def newspaper():
    W, H = 768, 1024; rnd = random.Random(4); im = Image.new("RGB", (W, H), "#e9e4d6"); d = ImageDraw.Draw(im); ink = "#2c2a27"; soft = "#8d877b"
    def centre(s, y, size, face="Bold"):
        f = ImageFont.truetype(SERIF % face, size); d.text((W / 2 - d.textlength(s, font=f) / 2, y), s, font=f, fill=ink)
    centre("MORNING NEWS", 26, 82); d.line([(36, 132), (W - 36, 132)], fill=ink, width=3); centre("Good news from everywhere", 138, 22, "Italic"); d.line([(36, 168), (W - 36, 168)], fill=ink, width=1)
    centre("SUNNY WEEK AHEAD", 178, 62)
    d.rectangle([36, 262, 480, 560], fill="#b9b4a6"); d.polygon([(36, 560), (36, 470), (150, 390), (250, 470), (340, 410), (480, 500), (480, 560)], fill="#77736a"); d.ellipse([360, 296, 424, 360], fill="#e4dfd0")
    bars(d, 500, 266, 232, 27, 11, soft, rnd, 5)
    for i in range(3): bars(d, 36 + i * 236, 660, 218, 30, 11, soft, rnd, 5)
    f = ImageFont.truetype(SERIF % "Bold", 38); d.text((36, 588), "New garden opens by the sea", font=f, fill=ink); d.line([(36, 640), (W - 36, 640)], fill=ink, width=1)
    im.save(os.path.join(O, "print_newspaper.jpg"), quality=86)


def page():
    W, H = 512, 768; rnd = random.Random(9); im = Image.new("RGB", (W, H), "#f3ecdb"); d = ImageDraw.Draw(im)
    bars(d, 64, 84, W - 128, 42, 14, "#938b7b", rnd, 4); im.save(os.path.join(O, "print_page.jpg"), quality=86)


if len(sys.argv) > 1: globe(sys.argv[1])
newspaper(); page()
