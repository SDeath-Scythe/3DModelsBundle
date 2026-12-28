"""Wardrobe in walnut: two sliding doors, one of them a mirror, with a hanging rail and shelf inside, and an open shelf column."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 1.80, .60, 2.25
T = .022
OPEN = .45                              # open shelf column on the right
PL = .070                               # plinth height
HEAD = .060                             # top rail that hides the door track

a = args()
root = start("wardrobe")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
inner = mat("wood_walnut_inside", "#b89f8c", .55, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
alu = mat("metal_aluminium", "#c9cacb", .28, metal=1)
steel = mat("metal_silver", "#cfcfce", .2, metal=1)
mirror = mat("mirror", "#eef1f2", .02, metal=1)
felt = mat("plastic_black", "#23211f", .7)

F, B = -D / 2, D / 2
xl, xr, xm = -W / 2 + T / 2, W / 2 - T / 2, W / 2 - OPEN - T / 2
def shift(o, u, v=0):
    for l in o.data.uv_layers[0].data: l.uv.x += u; l.uv.y += v
    return o
for i, (x, s, d) in enumerate(((xl, "left", 0), (xm, "middle", .0), (xr, "right", 0))):
    shift(box(f"side_{s}", (T, D - .001, H - T - .0005), (x, 0, (H - T - .0005) / 2), root, wood, bevel=.0018, grain="z"), .31 * i)
box("top", (W, D, T), (0, 0, H - T / 2), root, wood, bevel=.0018, grain="x")
cw = xm - xl - T; cx = (xm + xl) / 2      # closet: clear width and centre
ow = xr - xm - T; ox = (xm + xr) / 2      # open column
for n, w, x in (("closet", cw, cx), ("open", ow, ox)):
    box(f"back_{n}", (w - .001, .008, H - T - PL - .002), (x, B - .014, (H - T + PL) / 2), root, inner, bevel=.0006, grain="z")
    box(f"floor_{n}", (w - .001, D - .040, T), (x, .010, PL + T / 2), root, inner, bevel=.001, grain="x")
    box(f"plinth_{n}", (w - .001, .018, PL - .001), (x, F + .035, PL / 2 - .0005), root, wood, bevel=.001, grain="x")
# open column: five shelves
Z0, Z1 = PL + T, H - T
for i in range(1, 6):
    z = Z0 + (Z1 - Z0) * i / 6
    box(f"open_shelf_{i}", (ow - .001, D - .046, T), (ox, .001, z), root, wood, bevel=.0014, grain="x")
# closet inside: shelf above a hanging rail
box("closet_shelf", (cw - .001, D - .170, T), (cx, .058, 1.86), root, inner, bevel=.0014, grain="x")
bm = bmesh.new(); bm_cyl(bm, .0125, -cw / 2 + .0015, cw / 2 - .0015, 24, axis="x")
from_bm("hanging_rail", bm, root, steel, loc=(cx, .06, 1.77))
for sx, s in ((-1, "left"), (1, "right")):
    bm = bmesh.new(); bm_cyl(bm, .024, 0, .0050, 24, axis="x", bev=.001)
    from_bm(f"rail_flange_{s}", bm, root, steel, loc=(cx + sx * cw / 2 - (.0055 if sx > 0 else -.0005), .06, 1.77))
for i, x in enumerate((-.62, -.50, -.41, .05)):
    hg = empty(f"hanger_{i+1}", root, (x, .06, 1.77)); hg.rotation_euler = (0, 0, math.radians((8, -5, 11, -9)[i]))
    tube(f"hanger_{i+1}_hook", [(0, .0145 * math.cos(math.radians(195 - k * 14)), .0145 * math.sin(math.radians(195 - k * 14))) for k in range(16)] + [(0, .010, -.018), (0, 0, -.032), (0, 0, -.052)], .0017, root, steel, 8, parent=hg)
    arm = [(-.215, -.108), (-.15, -.082), (-.06, -.052), (0, -.045), (.06, -.052), (.15, -.082), (.215, -.108)]
    loft(f"hanger_{i+1}_wood", [[Vector((u, y, z + v)) for u, v in rounded_rect(.012, .024 - .010 * abs(y) / .215, .005, 3)] for y, z in arm], root, wood, dome=.004, uv=.3, parent=hg)
    bm = bmesh.new(); bm_cyl(bm, .0045, -.190, .190, 12, axis="y")
    from_bm(f"hanger_{i+1}_bar", bm, root, wood, loc=(0, 0, -.135), parent=hg)
    for sy in (-1, 1): tube(f"hanger_{i+1}_link_{'front' if sy < 0 else 'back'}", [(0, sy * .186, -.130), (0, sy * .200, -.106)], .004, root, wood, 8, parent=hg)
# door track, top rail
box("top_rail", (cw - .001, .018, HEAD), (cx, F + .0105, H - T - HEAD / 2 - .0005), root, wood, bevel=.0012, grain="x")
box("track_top", (cw - .001, .056, .010), (cx, F + .050, H - T - .0060), root, alu, bevel=.0008)
box("track_bottom", (cw - .001, .056, .005), (cx, F + .050, PL + T + .0027), root, alu, bevel=.0006)
# sliding doors: mirror in front on the left, walnut behind on the right
dz0, dz1 = PL + T + .0085, H - T - .014
dw = cw / 2 + .020
def door(n, x, y, panel):
    p = empty(f"door_{n}", root, (x, y, dz0))
    h = dz1 - dz0; fr = .024
    for sx, s in ((-1, "left"), (1, "right")):
        prism(f"door_{n}_stile_{s}", [(-fr / 2, -.012), (fr / 2, -.012), (fr / 2, .012), (-fr / 2, .012)], 0, h, root, alu, plane="xy", bevel=.002, loc=(sx * (dw / 2 - fr / 2), 0, 0), parent=p)
    for z, s in ((fr / 2, "bottom"), (h - fr / 2, "top")):
        box(f"door_{n}_rail_{s}", (dw - 2 * fr - .0006, .022, fr), (0, 0, z), root, alu, bevel=.0014, parent=p)
    box(f"door_{n}_panel", (dw - 2 * fr - .0006, .008, h - 2 * fr - .0006), (0, -.002, h / 2), root, panel, bevel=.0008, grain="z", parent=p)
    return p
door("mirror", cx - cw / 2 + dw / 2 + .0015, F + .0365, mirror)
door("wood", cx + cw / 2 - dw / 2 - .0015, F + .0635, wood)

finish(a, {
    "02_closeup_shelves": dict(direction=(-.35, -1, .15), box=((.35, -.3, 1.0), (.90, .1, 2.25)), lens=65),
    "03_door_join": dict(direction=(-.5, -1, .3), box=((-.12, -.32, 1.9), (.45, -.2, 2.25)), lens=70),
}, hero=(-.6, -1, .18))
