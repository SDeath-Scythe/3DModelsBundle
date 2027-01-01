"""A big cooling machine for a hotel roof with two fans on top that turn. 2.2 x 1.15 m, 1.45 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("rooftop-cooler")
m, dk, bk = steel("light"), steel("dark"), rubber(); W, D, H, z0 = 2.20, 1.15, 1.10, .200
for s in (-1, 1): box(f"rail_{1 if s < 0 else 2}", (W, .100, .100), (0, s * (D / 2 - .11), .1502), root, dk, bevel=.003)
for i, x in enumerate((-.85, 0, .85)):
    for s in (-1, 1): box(f"pad_{i+1}_{1 if s < 0 else 2}", (.160, .160, .0990), (x, s * (D / 2 - .11), .0497), root, mat("concrete", "#b9b5ab", .9), bevel=.008)
box("house", (W - .030, D - .030, H - .020), (0, 0, z0 + H / 2), root, bk, bevel=.002)
for sx in (-1, 1):
    for sy in (-1, 1): box(f"post_{sx+1}_{sy+1}", (.070, .070, H), (sx * (W / 2 - .035), sy * (D / 2 - .035), z0 + H / 2 + .0006), root, m, bevel=.006, seg=3)
holed("top", rr(W, D, .020, n=3), [round_(.405, (x, 0), 72) for x in (-.55, .55)], z0 + H + .0010, z0 + H + .040, root, m, plane="xy", bevel=.005)
for s in (-1, 1): box(f"base_{'front' if s < 0 else 'back'}", (W - .1408, .0200, .100), (0, s * (D / 2 - .0140), z0 + .0506), root, m, bevel=.002)
for s, t in ((-1, 0), (1, 180)):
    for i, x in enumerate((-.3525, .3525) if s > 0 else (-.710, 0.0)): coil(f"cooler_{'front' if s < 0 else 'back'}_{i+1}", .690 if s > 0 else .640, .960, (x, s * (D / 2 - .0090), z0 + .595), root, alu(), turn=t)
    if s > 0: box("mid_post_back", (.0140, .0200, .970), (0, D / 2 - .0100, z0 + .5950), root, m, bevel=.001)
for s in (-1, 1): coil(f"cooler_{'left' if s < 0 else 'right'}", 1.000, .960, (s * (W / 2 - .0090), 0, z0 + .595), root, alu(), turn=90 * s, n=50); box(f"base_{'left' if s < 0 else 'right'}", (.0200, D - .1408, .100), (s * (W / 2 - .0140), 0, z0 + .0506), root, m, bevel=.002)
x = .695; box("service_door", (.660, .0180, .980), (x, -D / 2 + .0060, z0 + .600), root, m, bevel=.004, seg=3)
box("service_handle", (.024, .020, .110), (x - .29, -D / 2 - .0132, z0 + .62), root, bk, bevel=.004); bolts("service_screws", [(x + sx * .300, -D / 2 - .0032, z0 + .600 + sz * .45) for sx in (-1, 1) for sz in (-1, 0, 1)][1:], .008, .005, root, zinc(), "-y"); text("AIR COOLING UNIT", .038, "words", root, dk, (x, -D / 2 - .0040, z0 + .95), depth=.0016); box("data_plate", (.16, .0016, .11), (x + .18, -D / 2 - .0042, z0 + .30), root, zinc(), bevel=0)
box("main_switch", (.100, .060, .140), (x - .10, -D / 2 - .0332, z0 + .42), root, steel("grey"), bevel=.006, seg=3); rod("main_switch_knob", .030, .016, (x - .10, -D / 2 - .0714, z0 + .42), root, mat("stop_red", "#c4231c", .35, coat=.5), 30, bev=.003, axis="y")
for i, xx in enumerate((-.55, .55)): fan(f"fan_{i+1}", .370, (xx, 0, z0 + H + .0410), root)
for i, (y, r) in enumerate(((.22, .030), (.34, .018))): tube(f"pipe_{i+1}", smooth_path([(W / 2 - .03, y - .0, z0 + .24 - .09 * i), (W / 2 + .05, y, z0 + .24 - .09 * i), (W / 2 + .09, y, z0 + .20 - .09 * i), (W / 2 + .09, y, .010)], 6), r, root, bk if i == 0 else mat("copper", "#b87345", .3, metal=1), 18)
finish(a, {"02_fans": dict(direction=(-.4, -1, 1.1), box=((-1, -.5, 1.2), (.2, .5, 1.45)), lens=55), "03_door": dict(direction=(.3, -1, .1), box=((.35, -.6, .3), (1.05, -.5, 1.25)), lens=65)}, hero=(-.6, -1, .55))
