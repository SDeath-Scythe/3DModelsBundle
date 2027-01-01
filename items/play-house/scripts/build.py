"""A small wooden house for children with a round window, a half door that opens and a pitched roof. 1.30 x 1.00 m, 1.45 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("play-house")
wd, cr, rf, sg = wood(), paint("cream"), paint("coral"), paint("sage"); W, D, H, T, top = 1.20, .92, .98, .022, 1.42
gable = [(-W / 2, .0004), (W / 2, .0004), (W / 2, H), (0, top), (-W / 2, H)]; door = [(-.44, .0600), (-.02, .0600), (-.02, .78)] + [(-.23 + .21 * math.cos(t), .78 + .21 * math.sin(t)) for t in (math.pi * i / 14 for i in range(1, 14))] + [(-.44, .78)]
holed("wall_front", gable, [door, round_(.150, (.300, .62)), round_(.075, (0, 1.16), 30)], -D / 2, -D / 2 + T, root, cr)
holed("wall_back", gable, [rr(.62, .42, .06, (0, .62))], D / 2 - T, D / 2, root, cr)
for s in (-1, 1): holed(f"wall_{'left' if s < 0 else 'right'}", [(-D / 2 + T + .0004, .0004), (D / 2 - T - .0004, .0004), (D / 2 - T - .0004, H - .010), (-D / 2 + T + .0004, H - .010)], [rr(.44, .36, .06, (0, .62))], s * (W / 2 - T) if s > 0 else -W / 2, W / 2 if s > 0 else -W / 2 + T, root, cr, plane="yz")
sl = math.atan2(top - H, W / 2); L = math.hypot(W / 2, top - H) + .13
for s in (-1, 1):
    n = 6; w = L / n
    for i in range(n):                                                 # the roof in round-edged boards that overlap a little
        u = -.006 + w * (i + .5); o = box(f"roof_{'left' if s < 0 else 'right'}_{i+1}", (w + .018, D + .10, .016), (0, 0, 0), root, rf if i % 2 else paint("rose"), bevel=.006, seg=3)
        o.rotation_euler = (0, s * sl, 0); o.rotation_euler[1] += s * math.radians(3.0); o.location = (s * (u * math.cos(sl) + .0250 * math.sin(sl)), 0, top - u * math.sin(sl) + .0250 * math.cos(sl))
rod("ridge", .024, D + .12, (0, 0, top + .0280), root, rf, 28, bev=.006, axis="y")
pv = empty("door", root, (-.436, -D / 2 + T / 2, 0)); holed("door_leaf", rr(.408, .46, .02, (.206, .296)), [round_(.040, (.206, .40), 28)], -.009, .009, root, sg, parent=pv); lathe("door_knob", [(0, 0), (.010, 0), (.010, -.012), (.019, -.020), (.019, -.030), (.010, -.036), (0, -.036)], root, paint("mustard"), 28, axis="y", loc=(.360, -.0092, .300), parent=pv)
box("window_box", (.36, .100, .080), (.300, -D / 2 - .0504, .400), root, wd, bevel=.008, seg=3); r = random.Random(2)
for i in range(5):
    x = .17 + .065 * i; h = .55 + .03 * (i % 2); cyl(f"stem_{i+1}", .0045, h - .4600, (x, -D / 2 - .050, .4406), root, sg, 12); k = ("mustard", "rose", "sky", "coral", "mustard")[i]
    holed(f"flower_{i+1}", cloud(.022, 6, (x, h)), [], -D / 2 - .060, -D / 2 - .044, root, paint(k), bevel=.003); cyl(f"flower_heart_{i+1}", .010, .024, (x, -D / 2 - .064, h), root, paint("cream"), 20, bev=.002, axis="y")
ring_ = lambda R, r_, y, z, nm: tube(nm, [(y[0] + R * math.cos(t), -D / 2 - .002, z + R * math.sin(t)) for t in (2 * math.pi * i / 48 for i in range(48))], r_, root, wd, 12, closed=True)
ring_(.156, .0110, (.300,), .62, "window_ring"); ring_(.080, .0080, (0,), 1.16, "attic_ring")
finish(a, {"02_front": dict(direction=(-.3, -1, .15), box=((-.5, -.6, .05), (.5, -.4, 1.0)), lens=60), "03_roof": dict(direction=(.8, -1, .8), box=((-.6, -.5, .9), (.6, .5, 1.45)), lens=60)}, hero=(-.6, -1, .4))
