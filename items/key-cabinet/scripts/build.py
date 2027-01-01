"""A wall cabinet for spare keys; its door opens and shows rows of numbered keys. 0.45 m wide, 0.55 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("key-cabinet")
m, z, br = steel("grey"), zinc(), mat("brass_key", "#c9a24d", .3, metal=1); W, H, D = .45, .55, .080
box("back", (W, .004, H), (0, -.0022, H / 2), root, m, bevel=0)
for s in (-1, 1): box(f"side_{'left' if s < 0 else 'right'}", (.0060, D - .0050, H), (s * (W - .0060) / 2, -.0044 - (D - .0050) / 2, H / 2), root, m, bevel=.001)
for i, zz in enumerate((.0030, H - .0030)): box(f"{'floor' if 0 else 'end'}_{i+1}", (W - .0126, D - .0050, .0060), (0, -.0044 - (D - .0050) / 2, zz), root, m, bevel=.001)
r = random.Random(6); ks = bmesh.new(); hk = bmesh.new(); C = [bmesh.new() for _ in range(3)]
for j in range(5):
    zz = H - .075 - .100 * j; box(f"strip_{j+1}", (W - .030, .0030, .022), (0, -.0062, zz), root, steel("light"), bevel=0)
    for i in range(8):
        x = -.175 + .050 * i; bm_tube(hk, [(x, -.0078, zz - .002), (x, -.0200, zz - .004), (x, -.0220, zz + .004)], .0011, 6); text(str(j * 8 + i + 1), .0085, f"number_{j*8+i+1}", root, steel("black"), (x + .012, -.0081, zz + .002), depth=.0004)
        if r.random() < .84:                                           # a key and its colored tag
            y = -.0170; bm_ring2 = [(x + .0055 * math.cos(t), y - .0016, zz - .0085 + .0055 * math.sin(t)) for t in (2 * math.pi * k / 14 for k in range(14))]; bm_tube(ks, bm_ring2, .0009, 5, closed=True)
            bm_box(C[(i + j) % 3], (.0150, .0028, .0240), (x - .0005, y - .0016, zz - .0270), bevel=.001); bm_box(ks, (.0030, .0016, .0300), (x + .0035, y - .0064, zz - .0330)); bm_cyl(ks, .0062, y - .0072, y - .0056, 16, (x + .0035, 0, zz - .0165), axis="y"); bm_box(ks, (.0040, .0015, .0035), (x + .0068, y - .0064, zz - .0430)); bm_box(ks, (.0030, .0015, .0028), (x + .0062, y - .0064, zz - .0370))
from_bm("hooks", hk, root, z, smooth=40); from_bm("keys", ks, root, br, smooth=30)
for n, (c, b) in enumerate(zip(("#c4473a", "#3f6fb0", "#e0a93a"), C)): from_bm(f"tags_{n+1}", b, root, mat(f"tag_{n+1}", c, .5))
p = empty("door", root, (-W / 2, -D - .0010, 0)); box("door_leaf", (W, .0120, H), (W / 2, -.0060, H / 2), root, m, bevel=.003, seg=3, parent=p); lathe("door_lock", [(0, 0), (.0130, 0), (.0130, -.0060), (.0100, -.0080), (0, -.0080)], root, z, 28, axis="y", loc=(W - .035, -.0122, H / 2), parent=p); text("KEYS", .034, "door_words", root, steel("black"), (W / 2, -.0128, H - .090), depth=.0010, parent=p)
p.rotation_euler = (0, 0, math.radians(-105)); bpy.context.view_layer.update()
finish(a, {"02_keys": dict(direction=(.3, -1, .1), box=((-.2, -.05, .25), (.15, 0, .54)), lens=85)}, hero=(.35, -1, .2))
