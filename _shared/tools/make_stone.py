"""Stone cladding for the outside walls: our own pictures, colour and relief. The white panels and the dark stone are 1.6 x 1.6 m, the cream blocks 2.4 x 3.2 m, so no pair of blocks comes back too soon.
Run: python3 _shared/tools/make_stone.py. The joints fall on multiples of 40 cm from the left edge of a wall section, so sections meet on a joint."""
import numpy as np, os, re
from PIL import Image
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_textures.py")).read()
exec(src[:src.index("def wood(")].replace("__file__", repr(os.path.abspath(__file__))))      # the noise and saving helpers
soft = lambda a: sum(np.roll(a, (i, j), (0, 1)) * w * v for i, w in ((-1, .25), (0, .5), (1, .25)) for j, v in ((-1, .25), (0, .5), (1, .25)))      # a small blur that wraps round


def blocks(rows, W, H, px, joint):
    """rows = [(y0, y1, [x joints])] in metres, y down from the top. Gives for every pixel the number of its block, the place within that block and how sharp the joint is there."""
    y, x = np.mgrid[0:round(H * px), 0:round(W * px)] / px; n, k = np.zeros(x.shape, int), 0; d, u0, v0 = (np.zeros(x.shape) for _ in range(3))
    for y0, y1, xs in rows:
        r = (y >= y0 - 1e-9) & (y < y1 - 1e-9); xs = sorted(xs)
        for a, b in zip(xs, xs[1:] + [xs[0] + W]):
            k += 1; u = (x - a + 1e-9) % W; q = r & (u < b - a); n[q] = k; u0[q] = u[q]; v0[q] = (y - y0)[q]
            d[q] = np.minimum.reduce([u, b - a - u, y - y0, y1 - y])[q]
    return n, u0, v0, np.clip((d - joint / 2) / .006, 0, 1), k + 1


def stone(name, rows, tones, seed, joint, dark, tilt, rough, vein=0, W=1.6, H=1.6, px=640, spread=.68):
    n, u, v, e, k = blocks(rows, W, H, px, joint); r = np.random.default_rng(seed); N = round(1.6 * px)
    t = .5 - spread / 2 + spread * r.permutation(np.linspace(0, 1, k)); shift = r.integers(0, N, (k, 2))
    at = (((v * px).astype(int) + shift[n, 0]) % N, ((u * px).astype(int) + shift[n, 1]) % N)      # every block is cut from another place, and nothing breaks where the picture starts again
    own, g = fbm(N, 5, 7, seed + 1, 6)[at], fbm(N, 40, 40, seed + 2, 4)[at]
    c = ramp(t[n] * .72 + own * .34 + g * .10 - .08, tones)
    if vein:
        q = np.exp(-(np.abs(fbm(N, 3, 9, seed + 5, 5) - .5) / .02) ** 2)[at]; c = c * (1 - vein * q[..., None]) + np.array(tones[0][1]) * vein * q[..., None]
    c = c * e[..., None] + np.array(dark) * (1 - e[..., None]); save(soft(c), name + ".jpg", 88)
    lean = r.uniform(-1, 1, (k, 2)) * tilt; h = e * joint * px * .55 + rough * (own * 1.4 + g * .5) + (lean[n, 0] * v + lean[n, 1] * u) * px * e
    save(normal(soft(h), .8), name + "_n.jpg", 86)


stone("stone_cream", [(.4 * i, .4 * (i + 1), [0, .8, 1.6] if i % 2 else [.4, 1.2, 2.0]) for i in range(8)],
      [(0, (208, 176, 134)), (.35, (224, 196, 154)), (.7, (235, 212, 174)), (1, (243, 226, 196))], 811, .008, (158, 131, 98), .004, 1.2, .10, W=2.4, H=3.2, px=480, spread=.56)
stone("stone_white", [(.8 * i, .8 * (i + 1), [0, .8]) for i in range(2)], [(0, (226, 221, 211)), (.5, (238, 234, 226)), (1, (247, 244, 238))], 822, .007, (184, 177, 165), .001, .4, .12)
r = np.random.default_rng(5); rows, h = [], [.08, .10, .06, .12, .08, .06, .10, .08, .12, .10, .06, .08, .10, .12, .08, .06, .10, .10]; h = np.array(h) * 1.6 / sum(h); at = np.concatenate([[0], np.cumsum(h)])
for a, b in zip(at, at[1:]):
    xs = [r.uniform(0, .5)]
    while xs[-1] - xs[0] < 1.0: xs.append(xs[-1] + r.uniform(.24, .44))
    rows.append((a, b, [q % 1.6 for q in xs]))
stone("stone_ledger", rows, [(0, (74, 60, 50)), (.35, (108, 88, 72)), (.7, (140, 116, 94)), (1, (170, 146, 120))], 833, .006, (38, 31, 27), .012, 2.4)
