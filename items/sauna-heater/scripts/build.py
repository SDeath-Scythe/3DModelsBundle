"""An electric sauna heater with a heap of stones on top and a wooden guard rail round it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("sauna-heater")
st, body, pn, dk = steel(), mat("steel_graphite", "#3b3c3e", .42, metal=.8), pine(), dark(); W, D = .40, .34
prism("body", rounded_rect(W, D, .030, 6), .1400, .6200, root, body, plane="xy", bevel=.004)
ring("rim", rounded_rect(W + .012, D + .012, .034, 6), rounded_rect(W - .030, D - .030, .020, 6), .6202, .7000, root, st, bevel=.002)
box("stone_bed", (W - .034, D - .034, .0300), (0, 0, .6360), root, dk, bevel=0)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): cyl(f"leg_{i+1}", .014, .1398, (x * .15, y * .12, 0), root, st, 20, bev=.002)
boards("vents", 5, (W - .100, .006, .012), (0, 0, .034), (0, -D / 2 - .0029, .220), root, dk, 0)
for i, x in enumerate((-.075, .075)):
    cyl(f"knob_{i+1}", .020, -.020, (x, -D / 2 - .0002, .500), root, st, 28, axis="y"); box(f"knob_mark_{i+1}", (.003, .0020, .012), (x, -D / 2 - .0212, .510), root, dk, bevel=0)
import random
rnd = random.Random(5); B = [bmesh.new(), bmesh.new()]
for layer, (k, sx, sy, z) in enumerate(((5, .29, .23, .690), (4, .24, .18, .738), (3, .13, .09, .780))):
    for i in range(k):
        for j in range(k - 1 if layer < 2 else 2):
            x = (i / (k - 1) - .5) * sx + rnd.uniform(-.008, .008); y = (j / max(1, (k - 2 if layer < 2 else 1)) - .5) * sy + rnd.uniform(-.008, .008)
            blob(B[rnd.random() < .4], (rnd.uniform(.062, .086), rnd.uniform(.055, .075), rnd.uniform(.046, .062)), (x, y, z + rnd.uniform(-.006, .006)), (rnd.uniform(-30, 30), rnd.uniform(-30, 30), rnd.uniform(0, 180)), rnd.randrange(999), .10, 1.5, 3)
from_bm("stones_dark", B[0], root, mat("stone_basalt", "#55534f", .85), smooth=60); from_bm("stones_light", B[1], root, mat("stone_olivine", "#7d7a70", .85), smooth=60)
for z, k in ((.44, "low"), (.66, "high")):
    for s in (-1, 1): box(f"guard_{k}_{'left' if s < 0 else 'right'}", (.022, .46, .048), (s * .270, 0, z), root, pn, bevel=.004, grain="y")
    for s in (-1, 1): box(f"guard_{k}_{'front' if s < 0 else 'back'}", (.5176, .022, .048), (0, s * .2190, z), root, pn, bevel=.004, grain="x")
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): box(f"guard_post_{i+1}", (.030, .030, .720), (x * .2430, y * .1920, .360), root, pn, bevel=.003, grain="z")
finish(a, {"02_stones": dict(direction=(-.4, -1, .8), box=((-.2, -.2, .62), (.2, .2, .82)), lens=70)}, hero=(-.55, -1, .55))
