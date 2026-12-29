"""Drinks station for a breakfast room: a walnut cabinet with a marble top, three doors, three drawers, and plates and bowls inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("drinks-station")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
inner = mat("wood_walnut_inside", "#b89f8c", .55, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
stone = mat("marble_cream", "#ffffff", .2, tex="marble_cream.jpg", coat=.4)
steel = mat("metal_silver", "#cfcfce", .24, metal=1)
dark = mat("plinth_black", "#242220", .7)
china = mat("china_white", "#f7f5f0", .16, coat=.5)
W, D, H, T = 1.40, .56, .90, .020
TOP, PL = .030, .080; F, B = -D / 2 + .022, D / 2
def grain(o, u):
    for l in o.data.uv_layers[0].data: l.uv.x += u
    return o
zt = H - TOP
box("plinth", (W - .060, D - .100, PL - .0005), (0, .020, PL / 2 - .0003), root, dark, bevel=.002)
box("bottom", (W, D - .044, T), (0, .0, PL + T / 2), root, wood, bevel=.0015, grain="x")
for i, x in enumerate((-W / 2 + T / 2, -W / 6, W / 6, W / 2 - T / 2)): grain(box(f"upright_{i+1}", (T, D - .046, zt - PL - T - .0008), (x, 0, (zt + PL + T) / 2), root, wood if i in (0, 3) else inner, bevel=.0012, grain="z"), .23 * i)
box("back", (W - 2 * T - .001, .008, zt - PL - T - .001), (0, B - .032, (zt + PL + T) / 2), root, inner, bevel=.0006, grain="x")
box("top_rail", (W - .0010, .020, .0200), (0, F + .012, zt - .0105), root, wood, bevel=.001, grain="x")
def rr(w, d, r, z): return [Vector((x, y, z)) for x, y in rounded_rect(w, d, r, 4)]
loft("stone_top", [rr(W + .016, D + .008, .005, zt), rr(W + .020, D + .012, .007, zt + .002), rr(W + .020, D + .012, .007, H - .0025), rr(W + .015, D + .007, .005, H)], root, stone, loc=(0, -.006, 0), uv=1.5, smooth=35)
XS = [-W / 2 + T, -W / 6 - T / 2, -W / 6 + T / 2, W / 6 - T / 2, W / 6 + T / 2, W / 2 - T]
DR, DH = .162, zt - .006                                      # drawer height, and where the row starts
for i, n in enumerate(("left", "middle", "right")):
    x0, x1 = XS[2 * i], XS[2 * i + 1]; cx, w = (x0 + x1) / 2, x1 - x0; g = W / 3 - .004; gx = (i - 1) * W / 3
    box(f"shelf_{n}", (w - .001, D - .110, .018), (cx, .012, .400), root, inner, bevel=.001, grain="x")
    # drawer with a front, a box and a handle
    P = empty(f"drawer_{n}", root, (cx, F, DH - DR / 2))
    grain(box(f"drawer_{n}_front", (g, .020, DR - .004), (gx - cx, -.0105, 0), root, wood, bevel=.0022, grain="x", parent=P), .31 * i)
    for sx, s in ((-1, "left"), (1, "right")): box(f"drawer_{n}_side_{s}", (.012, D - .130, .090), (sx * (w / 2 - .0200), (D - .130) / 2 + .0002, -.006), root, inner, bevel=.001, grain="y", parent=P)
    box(f"drawer_{n}_bottom", (w - .0530, D - .144, .008), (0, (D - .130) / 2, -.046), root, inner, bevel=.0005, grain="x", parent=P)
    box(f"drawer_{n}_end", (w - .0530, .012, .080), (0, D - .1370, -.002), root, inner, bevel=.0005, grain="x", parent=P)
    tube(f"drawer_{n}_handle", smooth_path([Vector((gx - cx - .060, -.020, .010)), Vector((gx - cx - .060, -.044, .010)), Vector((gx - cx - .050, -.050, .010)), Vector((gx - cx + .050, -.050, .010)), Vector((gx - cx + .060, -.044, .010)), Vector((gx - cx + .060, -.020, .010))], 4), .0045, root, steel, 12, parent=P)
    # door below
    z0, z1 = PL + .002, DH - DR - .002; hx = gx - g / 2                    # hinges on the left
    Q = empty(f"door_{n}", root, (hx, F - .0005, z0))
    grain(box(f"door_{n}_panel", (g, .020, z1 - z0), ((gx - hx), -.0100, (z1 - z0) / 2), root, wood, bevel=.0022, grain="z", parent=Q), .17 * i + .1)
    ex = gx - hx + g / 2 - .040
    tube(f"door_{n}_handle", smooth_path([Vector((ex, -.0195, z1 - z0 - .185)), Vector((ex, -.0435, z1 - z0 - .185)), Vector((ex, -.0495, z1 - z0 - .175)), Vector((ex, -.0495, z1 - z0 - .075)), Vector((ex, -.0435, z1 - z0 - .065)), Vector((ex, -.0195, z1 - z0 - .065))], 4), .0045, root, steel, 12, parent=Q)
# plates and bowls behind the doors
import random; random.seed(3)
def stack(name, r, h, step, n, x, y, z, prof):
    bm = bmesh.new()
    for i in range(n): bm_lathe(bm, [(a * r, b * h) for a, b in prof], 40, (x + random.uniform(-.0008, .0008), y + random.uniform(-.0008, .0008), z + i * step))
    from_bm(name, bm, root, china, smooth=50)
PL_ = [(0, .12), (.58, .12), (.60, 0), (.66, 0), (.74, .30), (.985, .92), (1, 1), (.98, 1.03), (.72, .52), (.62, .32), (0, .32)]
BO_ = [(0, .05), (.42, .05), (.44, 0), (.50, 0), (.56, .06), (.80, .35), (1, .98), (.985, 1), (.96, .98), (.76, .38), (.50, .12), (0, .10)]
for i, (x, r, n) in enumerate(((-.560, .100, 14), (-.350, .100, 11), (-.010, .115, 9), (.350, .080, 16), (.550, .080, 13))):
    stack(f"plates_{i+1}", r, .020, .0068, n, x, .000, .4094, PL_)
for i, (x, n) in enumerate(((-.560, 6), (-.380, 5), (-.100, 6), (.100, 4), (.360, 6), (.540, 6))):
    stack(f"bowls_{i+1}", .070, .055, .0190, n, x, .000, PL + T + .0004, BO_)
finish(a, {
    "02_closeup_handles": dict(direction=(-.4, -1, .45), box=((-.72, -.32, .62), (-.2, -.1, .92)), lens=65),
    "03_corner": dict(direction=(.8, -1, .5), box=((.40, -.32, .60), (.72, .10, .92)), lens=65),
}, hero=(-.5, -1, .4))
