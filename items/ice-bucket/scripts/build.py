"""A double steel ice bucket full of ice, with two handles and tongs across the rim. 0.24 m wide, 0.2 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("ice-bucket")
st, pl = brushed(), steel()
lathe("bucket", [(0, 0), (.0720, 0), (.0760, .002), (.0800, .010), (.0930, .1480), (.0950, .1560), (.0990, .1590), (.1000, .1620), (.0985, .1650), (.0940, .1655), (.0900, .1630), (.0880, .1560), (.0760, .0160), (0, .0140)], root, st, 88, smooth=50)
lathe("band", [(.0862, .0700), (.0873, .0704), (.0885, .0820), (.0877, .0824), (.0862, .0700)], root, brass(), 88)
for s in (-1, 1):
    k = "left" if s < 0 else "right"; tube(f"handle_{k}", smooth_path([(s * .0885, -.030, .1180), (s * .1080, -.030, .1250), (s * .1180, 0, .1270), (s * .1080, .030, .1250), (s * .0885, .030, .1180)], 8), .0045, root, brass(), 16)
    for q in (-1, 1): lathe(f"rosette_{k}_{1 if q < 0 else 2}", [(0, 0), (.0100, 0), (.0100, s * .003), (.0060, s * .005), (0, s * .005)], root, brass(), 24, axis="x", loc=(s * .0862, q * .030, .1180))
import random; r = random.Random(4); bm = bmesh.new(); done = []
for lay, z in enumerate((.1180, .1420, .1620)):
    for i in range(400):
        q, t = (.062 if lay < 2 else .046) * math.sqrt(r.random()), r.uniform(0, 6.28); p = Vector((q * math.cos(t), q * math.sin(t), z + r.uniform(-.004, .004)))
        if all((p - o).length > .0250 for o in done): ice(bm, p, r.uniform(.022, .027), i); done.append(p)
from_bm("ice", bm, root, mat("ice", "#e9f4f7", .08, alpha=.62, coat=.5), smooth=40); cyl("ice_below", .0790, .0060, (0, 0, .0990), root, mat("ice_deep", "#d5e6ea", .2), 48)
for s in (-1, 1):                                                       # the tongs lie across the rim
    w = .0060; tube(f"tongs_{1 if s < 0 else 2}", smooth_path([(-.108, .030, .1715), (-.085, .030 + s * .014, .1720), (-.020, .030 + s * .016, .1830), (.060, .030 + s * .013, .1790), (.098, .030 + s * .009, .1690), (.116, .030 + s * .006, .1660)], 6), .0032, root, pl, 12)
    lathe(f"tongs_cup_{1 if s < 0 else 2}", [(0, 0), (.0070, .0008), (.0090, .003), (.0080, .0035), (0, .0016)], root, pl, 20, loc=(.116, .030 + s * .010, .1640))
finish(a, {"02_ice": dict(direction=(-.3, -1, 1), box=((-.1, -.1, .12), (.1, .1, .2)), lens=80)}, hero=(-.45, -1, .55))
