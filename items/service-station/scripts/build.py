"""The waiters' cabinet, 1.4 m wide: two oak doors and two drawers under a pale stone top, with a wall panel and two oak shelves that hold plates, bowls, glasses and menus."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("service-station")
W, D, H = 1.40, .44, .88; o = oak(); inn = mat("board_pale", "#e4ddcf", .6); st = mat("stone_grey", "#d9d5cc", .35, normal="paint_n.jpg", nstr=.08, coat=.2); k = steel(); t = .019
box("plinth", (W - .08, D - .06, .079), (0, -D / 2 + .010, .0400), root, black(), bevel=0)
for x, n in ((-W / 2 + t / 2, "left"), (W / 2 - t / 2, "right")): box(f"side_{n}", (t, D, H - .0802), (x, -D / 2, .0801 + (H - .0802) / 2), root, o, bevel=.0015, uv=.55, grain="z")
Xs = .18                                                                                  # middle of the board between the doors and the drawers
box("floor_board", (W - 2 * t - .0006, D - .004, t), (0, -D / 2 + .0015, .0801 + t / 2), root, inn, bevel=0); box("roof_board", (W - 2 * t - .0006, D - .004, t), (0, -D / 2 + .0015, H - t / 2 - .0006), root, inn, bevel=0)
box("back_board", (W - 2 * t - .0006, .006, H - .0802 - 2 * t - .0012), (0, -.0035, (.0801 + H) / 2), root, inn, bevel=0)
box("middle_board", (t, D - .012, H - .0802 - 2 * t - .0012), (Xs, -D / 2 - .0020 + .0008, (.0801 + H) / 2 - .0002), root, inn, bevel=0)
box("inside_shelf", (Xs - t / 2 + W / 2 - t - .0006, D - .060, .018), ((Xs - t / 2 - W / 2 + t) / 2, -D / 2 + .018, .47), root, inn, bevel=0)
top("stone_top", [(-W / 2 - .006, .0), (-W / 2 - .006, -D - .026), (W / 2 + .006, -D - .026), (W / 2 + .006, 0)], H + .0002, H + .0302, root, st, bevel=.003)
z0, z1, yf = .0835, H - .004, -D - .0002                                                   # the fronts
x0, x1 = -W / 2 + .0015, Xs - .0015; mid = (x0 + x1) / 2; dw = (x1 - x0) / 2 - .0015
for s, n, hx in ((-1, "left", x0), (1, "right", x1)):
    P = empty(f"door_{n}", root, (hx, yf - t, 0)); cx = -s * dw / 2
    box(f"door_front_{n}", (dw, t, z1 - z0), (cx, t / 2, (z0 + z1) / 2), root, o, bevel=.0015, uv=.55, grain="z", parent=P)
    gx = -s * (dw - .035); tube(f"door_pull_{n}", [(gx, .002, .60), (gx, -.024, .60), (gx, -.026, .602), (gx, -.026, .758), (gx, -.024, .76), (gx, .002, .76)], .0045, root, k, 10, parent=P)
bx0, bx1 = Xs + .0015, W / 2 - .0015; bw = bx1 - bx0; bm_ = (bx0 + bx1) / 2; cells = [(z1 - .190, z1), (z0, z1 - .193)]
iw = W / 2 - t - Xs - t / 2 - .010
for i, (q0, q1) in enumerate(cells):
    P = empty(f"drawer_{i+1}", root, (bm_, yf, 0)); box(f"drawer_front_{i+1}", (bw, t, q1 - q0), (0, -t / 2, (q0 + q1) / 2), root, o, bevel=.0015, uv=.55, grain="z", parent=P)
    zc = q1 - .050; tube(f"drawer_pull_{i+1}", [(-.08, -t + .002, zc), (-.08, -t - .024, zc), (-.078, -t - .026, zc), (.078, -t - .026, zc), (.08, -t - .024, zc), (.08, -t + .002, zc)], .0045, root, k, 10, parent=P)
    b0 = q0 + .022; h = min(.120, q1 - q0 - .060); cx = (Xs + t / 2 + W / 2 - t) / 2 - bm_; dl = .360
    slab(f"drawer_sides_{i+1}", [cx - iw / 2, cx - iw / 2 + .012, cx + iw / 2 - .012, cx + iw / 2], [.0004, .0124, dl - .012, dl], 0, h, root, inn, [(1, 1)], bevel=0, parent=P)
    ob = bpy.data.objects[f"drawer_sides_{i+1}"]; me = ob.data
    for v in me.vertices: v.co = Vector((v.co.x, v.co.z, b0 + v.co.y))
    me.flip_normals() if sum(p.normal.z * p.area for p in me.polygons if p.center.z > b0 + h - .001) < 0 else None
    box(f"drawer_floor_{i+1}", (iw - .0236, dl - .0236, .006), (cx, .0002 + dl / 2, b0 + .0040), root, inn, bevel=0, parent=P)
    if i == 0:                                                                             # cutlery in the top drawer
        for j in range(3): box(f"divider_{j+1}", (.005, dl - .026, .050), (cx - iw / 2 + .012 + (iw - .024) * (j + 1) / 4, .0002 + dl / 2, b0 + .0325), root, inn, bevel=0, parent=P)
        def flat_(bm, pts, z): bm_prism(bm, pts, z, z + .0016, plane="xy")
        def mirror_(h): return h + [(-x, y) for x, y in h[::-1]]
        knife = [(.0045, 0), (.0060, .085), (.0085, .092), (.0090, .150), (.0060, .180), (0, .190), (-.0055, .180), (-.0045, .092), (-.0060, .085), (-.0045, 0)]
        fork = mirror_([(.0060, 0), (.0030, .090), (.0035, .120), (.0110, .138), (.0115, .185), (.0085, .185), (.0080, .150), (.0055, .150), (.0050, .185), (.0020, .185), (.0015, .150)])
        def spoon(l, w): return mirror_([(.0060 * l, 0), (.0028 * l, .100 * l)] + [(w * math.sin(t), (.155 - .032 * math.cos(t)) * l) for t in [math.pi * q / 9 for q in range(1, 9)]])
        for j, shape in enumerate((fork, knife, spoon(1, .0190), spoon(.72, .0140))):
            bm = bmesh.new(); u = cx - iw / 2 + .012 + (iw - .024) * (j + .5) / 4
            for q in range(6): dx = (-1 if q % 2 else 1) * .022 + .0015 * (q // 2); flat_(bm, [(u + dx + x, .070 + .002 * (q // 2) + y) for x, y in shape], b0 + .0074 + .0019 * (q // 2))
            from_bm(f"cutlery_{j+1}", bm, root, k, smooth=30, parent=P)
# the wall panel and the shelves
Z2 = 1.98; box("wall_panel", (W, .018, Z2 - H - .0306), (0, -.0092, (Z2 + H + .0306) / 2), root, mat("panel_cream", "#e6e0d2", .55), bevel=.0015)
SH = [1.30, 1.66]
for i, z in enumerate(SH): box(f"shelf_{i+1}", (W, .250, .032), (0, -.0186 - .125, z), root, o, bevel=.003, uv=.9)
def stack(name, x, y, z, r, h, n, p, m): 
    """n plates or bowls on each other, drawn as one turned shape."""
    P = [(0, 0), (r * .55, 0), (r * .60, .003)]
    for i in range(n): P += [(r * .98, i * p + h - .003), (r, i * p + h - .001), (r * .985, i * p + h + .0015), (r * .90, i * p + h - .002) if i < n - 1 else (r * .62, i * p + .007)]
    lathe(name, P + [(0, (n - 1) * p + .006)], root, m, 40, (x, y, z), uv=.25)
c = clay("#f2eee6"); z = SH[0] + .0162; y = -.145
stack("dinner_plates", -.54, y, z, .115, .018, 9, .0085, c); stack("side_plates", -.30, y, z, .085, .015, 9, .0075, c); stack("bowls", -.09, y, z, .075, .050, 4, .016, c)
g = mat("glass_clear", "#dfeaea", .03, alpha=.13); bm = bmesh.new()
for i in range(8):
    x = .12 + (i % 4) * .085; bm_lathe(bm, [(0, 0), (.029, 0), (.031, .003), (.035, .105), (.0345, .106), (.033, .105), (.0285, .010), (0, .009)], 24, (x, y - .045 + (i // 4) * .088, z + .0002))
from_bm("glasses", bm, root, g, smooth=50)
bm = bmesh.new()
for i in range(6): bm_box(bm, (.012, .150, .215), (.525 + i * .0135, y, z + .1078 + .0002), .0015, 1)
from_bm("menus", bm, root, mat("menu_cover", "#7c4a36", .6)); box("menu_end", (.006, .160, .150), (.525 - .0102, y, z + .0752), root, k, bevel=.001)
z = SH[1] + .0162; bm = bmesh.new()
for i in range(10):
    x = -.60 + (i % 5) * .098; bm_lathe(bm, [(0, 0), (.022, 0), (.026, .004), (.040, .040), (.041, .066), (.0395, .067), (.038, .065), (.036, .040), (.020, .009), (0, .008)], 24, (x, y - .050 + (i // 5) * .100, z + .0002))
from_bm("cups", bm, root, c, smooth=50, uv=.25)
rnd = random.Random(2); bm = bmesh.new()                                                 # folded napkins, one on the other, never quite square
for i in range(9):
    w0 = len(bm.verts); bm_box(bm, (.160 + rnd.uniform(-.004, .004), .160, .0078), (.10 + rnd.uniform(-.003, .003), y + rnd.uniform(-.003, .003), z + .0042 + i * .0081), .0032, 3); bm.verts.ensure_lookup_table()
    bmesh.ops.rotate(bm, verts=bm.verts[w0:], cent=(.10, y, 0), matrix=Matrix.Rotation(rnd.uniform(-.035, .035), 3, "Z"))
from_bm("napkins", bm, root, canvas(), smooth=50, uv=.3)
for i, nm in enumerate(("door_front_left", "door_front_right", "drawer_front_1", "drawer_front_2")):                                                  # each front is cut from another part of the board
    for u in bpy.data.objects[nm].data.uv_layers[0].data: u.uv = (u.uv[0] + .29 * i, u.uv[1] + .37 * i)
for i, x in enumerate((.30, .41, .52)): lathe(f"carafe_{i+1}", [(0, 0), (.040, 0), (.044, .006), (.046, .060), (.040, .110), (.020, .150), (.018, .180), (.024, .200), (.0225, .201), (.016, .180), (.018, .150), (.037, .110), (.042, .060), (.040, .012), (0, .010)], root, g, 32, (x, y, z + .0002))
stack("spare_plates", -.35, -.20, .0801 + t + .0002, .125, .018, 12, .0085, c); stack("spare_bowls", -.35, -.20, .4792, .085, .055, 5, .018, c)
finish(a, {"02_closeup_shelves": dict(direction=(-.5, -1, .25), box=((-.70, -.28, 1.26), (.30, 0, 1.90)), lens=60),
           "03_closeup_drawers": dict(direction=(.5, -1, .35), box=((.10, -.50, .45), (.72, -.30, .95)), lens=65)}, hero=(-.55, -1, .28))
