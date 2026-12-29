"""Weight bench with black pads: the back is tipped up, and four foam rollers at the front hold your legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("weight-bench")
pad = mat("leather_black", "#1c1c1e", .52, normal="paint_n.jpg", nstr=.12)
steel = mat("steel_grey", "#a3a6aa", .38, metal=.7)
foam = mat("grip_black", "#141416", .8)
black = mat("plastic_black", "#1d1e21", .5)
chrome = mat("metal_chrome", "#d6d8da", .16, metal=1)
def V(*p): return Vector(p)
def beam(name, pts, w, h, m=steel, up=V(0, 0, 1), **k):
    P = [V(*p) for p in pts]; rg = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); x = V(1, 0, 0); n = x.cross(t).normalized()
        rg.append([p + x * u + n * v for u, v in rounded_rect(w, h, .007, 3)])
    return loft(name, rg, root, m, smooth=40, uv=.4, **k)
SEAT = .455                                                # top of the pads
# frame
for n, y, L in (("front", -.60, .46), ("back", .62, .52)):
    box(f"foot_bar_{n}", (L, .055, .045), (0, y, .0300), root, steel, bevel=.004)
    for sx, s in ((-1, "left"), (1, "right")): box(f"foot_cap_{n}_{s}", (.050, .066, .056), (sx * L / 2, y, .0285), root, black, bevel=.006)
beam("spine", [(0, -.60, .075), (0, .62, .075)], .055, .050)
beam("front_post", [(0, -.52, .095), (0, -.44, .372)], .051, .055)
beam("back_post", [(0, .165, .095), (0, .085, .360)], .051, .055)
beam("top_beam", [(0, -.572, .372), (0, .150, .372)], .055, .042)
def cushion_pad(name, y0, y1, w, z, t=.052, **k):
    c, d = (y0 + y1) / 2, y1 - y0
    rg = [[V(x, c + y, z + q) for x, y in rounded_rect(w - 2 * i, d - 2 * i, .035, 6)] for q, i in ((-t, .010), (-t + .006, .002), (-t + .014, 0), (-.016, 0), (-.006, .004), (-.001, .013), (.002, .030))]
    return loft(name, rg, root, pad, smooth=60, uv=.25, **k)
cushion_pad("seat_pad", -.420, .020, .300, SEAT)
box("seat_plate", (.20, .36, .011), (0, -.20, SEAT - .0570), root, black, bevel=.001)
# back rest on its hinge, tipped up
HY, HZ, T = .055, .372, 40
k = empty("backrest", root, (0, HY, HZ)); k.rotation_euler = (math.radians(T), 0, 0)
cyl("hinge_pin", .012, .110, (-.055, HY, HZ), root, chrome, 20, axis="x")
cushion_pad("back_pad", .020, .790, .300, SEAT - HZ, parent=k)
box("back_plate", (.20, .70, .008), (0, .40, SEAT - HZ - .0565), root, black, bevel=.001, parent=k)
for sx, s in ((-1, "left"), (1, "right")): box(f"back_rail_{s}", (.012, .60, .036), (sx * .040, .294, .0040), root, steel, bevel=.002, parent=k)
# prop: a rod from the rails to a notched plate on the frame
q0 = Matrix.Rotation(math.radians(T), 4, "X") @ V(0, .400, .004) + V(0, HY, HZ)
cyl("prop_pin", .008, .100, (-.050, .400, .004), root, chrome, 16, axis="x", parent=k)
sp = empty("prop", root, (0, .520, .130))
d = q0 - V(0, .520, .130)
beam("prop_bar", [(0, 0, 0), tuple(d)], .040, .022, parent=sp)
cyl("prop_foot", .010, .070, (-.035, .520, .130), root, chrome, 16, axis="x")
prism("notch_plate", [(.43, .096), (.60, .096), (.60, .135), (.54, .152), (.43, .135)], -.029, -.023, root, black, plane="yz", bevel=.001, seg=1)
prism("notch_plate_2", [(.43, .096), (.60, .096), (.60, .135), (.54, .152), (.43, .135)], .023, .029, root, black, plane="yz", bevel=.001, seg=1)
# leg rollers
beam("leg_post", [(0, -.545, .520), (0, -.600, .180)], .045, .030)
for n, y, z in (("top", -.545, .505), ("bottom", -.592, .230)):
    cyl(f"roller_bar_{n}", .010, .480, (-.240, y, z), root, chrome, 18, axis="x")
    for sx, s in ((-1, "left"), (1, "right")):
        x = .026 if sx > 0 else -.226
        cyl(f"roller_{n}_{s}", .048, .200, (x, y, z), root, foam, 32, bev=.008, axis="x")
        cyl(f"roller_cap_{n}_{s}", .020, .010, (sx * .2315 - .005, y, z), root, black, 20, bev=.002, axis="x")
finish(a, {
    "02_closeup_rollers": dict(direction=(-.8, -1, .5), box=((-.25, -.66, .1), (.25, -.35, .56)), lens=65),
    "03_hinge": dict(direction=(-1, .5, .15), box=((-.16, 0, .05), (.16, .66, .60)), lens=65),
}, hero=(-1, -.8, .5))
