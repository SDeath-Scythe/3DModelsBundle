"""A taxi stand sign, 2.7 m high: a yellow box with the word TAXI on both sides that shines at night, on a steel post with a small plate."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *
from lettering import letters
a = args()
root = start("taxi-sign")
st = charcoal(); yel = mat("sign_yellow", "#f2b91d", .4, emit="#f2b91d", estr=.35); blk = mat("sign_black", "#1c1d1f", .5)
cyl("footing", .15, .04, (0, 0, 0), root, concrete(), 40, bev=.008)
cyl("post", .035, 2.30, (0, 0, .04), root, st, 32); lathe("collar", [(.0345, .04), (.065, .04), (.065, .052), (.045, .062), (.0345, .066)], root, st, 32)
box("sign_box", (.86, .15, .36), (0, 0, 2.52), root, yel, bevel=.018, seg=3)
for i, z in enumerate((2.335, 2.705)): box(f"sign_rail_{i+1}", (.80, .11, .022), (0, 0, z), root, st, bevel=.004)
box("plate", (.34, .008, .24), (0, -.046, 1.80), root, mat("sign_white", "#f4f4f1", .35), bevel=.002)
for i, z in enumerate((1.74, 1.86)): box(f"plate_clip_{i+1}", (.09, .05, .022), (0, -.018, z), root, galv(), bevel=.003)
letters("plate_text", "24 H", .105, root, blk, (0, -.0508, 1.80), res=6)
for n, s, t in (("front", -1, 0), ("back", 1, 180)):
    letters(f"word_{n}", "TAXI", .27, root, blk, (0, s * .0758, 2.52), rot=(90, 0, t), res=8, spacing=1.06); bpy.data.objects[f"word_{n}"].rotation_euler = (0, 0, math.radians(t))
    bm = bmesh.new()
    for j in range(2):
        for i in range(20):
            if (i + j) % 2: bm_box(bm, (.041, .002, .018), (-.3895 + .041 * i, s * .0755, 2.366 + .018 * j))
    from_bm(f"checks_{n}", bm, root, blk, smooth=0)

finish(a, {
    "02_closeup_box": dict(direction=(-.5, -1, .1), box=((-.43, -.08, 2.3), (.43, .08, 2.75)), lens=65),
    "03_plate": dict(direction=(-.5, -1, .1), box=((-.18, -.06, 1.62), (.18, .04, 1.98)), lens=65),
}, hero=(-.5, -1, .12))
