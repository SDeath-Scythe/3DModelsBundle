"""Cubicle for a public toilet, 1.20 m wide: a front with a door and one side wall on the right, on short steel feet. Stand several side by side against a wall.
The wall behind is on y = 0 and the front is 1.50 m out. The door hangs on the pivot "door_leaf" and swings in."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("toilet-cubicle")
lam = mat("laminate_walnut", "#c9a98e", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.12, coat=.15)
edge = mat("laminate_edge", "#3b2f27", .5)
steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
green = mat("lock_green", "#3f8f4f", .4)
white = mat("paper_white", "#f4f3ef", .9)
W, D, Z0, Z1, T = 1.200, 1.500, .150, 2.000, .020
DW = .620                                              # door
def panel(name, size, c, **k):
    """A board with dark edges: a solid core that shows on the rim, and a sheet of wood on both faces."""
    ax = min(range(3), key=lambda i: size[i]); s = list(size); s[ax] -= .0016
    box(name + "_core", s, c, root, edge, bevel=.0015, **k)
    for sg in (-1, 1):
        q = [v - .0036 for v in size]; q[ax] = .0008; p = list(c); p[ax] += sg * (size[ax] / 2 - .0004)
        box(f"{name}_{'a' if sg < 0 else 'b'}", q, p, root, lam, bevel=0, grain="z", **k)
yf = -D + T / 2
panel("side", (T, D - T - .002, Z1 - Z0), (W / 2 - T / 2, -(D - T) / 2, (Z0 + Z1) / 2))
xl, xr = -W / 2, W / 2; dl = -.330; dr = dl + DW + .006
panel("front_left", (dl - xl - .001, T, Z1 - Z0), ((xl + dl) / 2, yf, (Z0 + Z1) / 2))
panel("front_right", (xr - dr - .001, T, Z1 - Z0), ((xr + dr) / 2, yf, (Z0 + Z1) / 2))
prism("head_rail", rounded_rect(.030, .044, .006, 5, c=(yf, Z1 + .0225)), xl + .0005, xr - .0005, root, steel, plane="yz", bevel=.001)
for x, y, n in ((xl + .060, yf, "front_left"), (xr - .010, yf, "front_right"), (xr - T / 2, -.160, "back")):
    cyl(f"foot_{n}", .0110, Z0 - .006, (x, y, .006), root, steel, 24)
    cyl(f"foot_plate_{n}", .0300, .0060, (x, y, .0002), root, steel, 32, bev=.0015)
    box(f"foot_clamp_{n}", (.034, .034, .050), (x, y, Z0 + .012), root, steel, bevel=.004, seg=3)
box("wall_bracket", (.030, .030, Z1 - Z0 - .1), (W / 2 - T - .0152, -.0152, (Z0 + Z1) / 2), root, steel, bevel=.002)
# door
pv = empty("door_leaf", root, (dl + .003, yf + T / 2, 0))
panel("door", (DW, T, Z1 - Z0 - .010), (DW / 2, -T / 2, (Z0 + Z1) / 2), parent=pv)
for i, z in enumerate((Z0 + .18, Z1 - .18)):
    cyl(f"hinge_{i+1}", .0075, .080, (0, 0, z - .04), root, steel, 20, bev=.001, parent=pv)
hx, hz = DW - .055, 1.020
for y, sg, n in ((-T, -1, "outside"), (0, 1, "inside")):
    cyl(f"lock_ring_{n}", .0270, sg * .0060, (hx, y + sg * .0002, hz), root, steel, 40, bev=.0012, axis="y", parent=pv)
cyl("lock_mark", .0150, -.0010, (hx, -T - .0063, hz), root, green, 32, axis="y", parent=pv)
prism("lock_knob", rounded_rect(.012, .040, .005, 6), .0064, .0220, root, steel, bevel=.0015, loc=(hx, 0, hz), parent=pv)
bm = bmesh.new(); bm_tube(bm, smooth_path([(0, 0, 0), (0, -.030, .004), (0, -.034, .020), (0, -.034, .100), (0, -.030, .116), (0, 0, .120)], 6), .0060, 14); from_bm("pull", bm, root, steel, loc=(hx, -T, hz - .200), smooth=60, parent=pv)
bm = bmesh.new(); bm_tube(bm, smooth_path([(0, 0, .030), (0, .022, .026), (0, .034, .004), (0, .046, .006), (0, .050, .026)], 6), .0045, 12); from_bm("coat_hook", bm, root, steel, loc=(DW / 2, .0005, 1.62), smooth=60, parent=pv)
prism("hook_plate", rounded_rect(.026, .060, .006, 5), .0002, .0040, root, steel, bevel=.0008, loc=(DW / 2, 0, 1.646), parent=pv)
# paper holder on the side wall
px, py, pz = W / 2 - T, -.720, .780
prism("holder_plate", rounded_rect(.150, .060, .008, 5), -.0040, -.0002, root, steel, plane="yz", bevel=.0008, loc=(px, py, pz + .050))
bm = bmesh.new(); bm_tube(bm, smooth_path([(0, .068, .046), (-.050, .068, .046), (-.062, .068, .030), (-.062, .068, .010), (-.062, .056, 0), (-.062, -.064, 0)], 6), .0045, 12); from_bm("holder_arm", bm, root, steel, loc=(px - .004, py, pz), smooth=60)
lathe("paper_roll", [(.0200, -.048), (.0520, -.048), (.0530, -.046), (.0530, .046), (.0520, .048), (.0200, .048), (.0200, -.048)], root, white, 40, loc=(px - .066, py, pz - .0155), axis="y")
finish(a, {
    "02_closeup_lock": dict(direction=(-.55, -1, .3), box=((.02, -1.56, .80), (.36, -1.48, 1.20)), lens=80),
    "03_inside": dict(direction=(-1, .9, .5), box=((-.2, -1.5, .5), (.6, -.3, 2.0)), lens=45),
}, hero=(-.7, -1, .35))
