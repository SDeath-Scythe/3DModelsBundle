"""A bus stop with a shelter, 3.6 m wide: dark steel posts, glass at the back and one side, a wooden seat, a lit panel with a line map, and a round bus sign on a pole at the corner."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *
from lettering import letters
a = args()
root = start("bus-shelter")
W, D, H = 3.60, 1.45, 2.45
st = charcoal(); glass = mat("glass_tint", "#a9c4cc", .05, alpha=.28); wood = mat("wood_honey", "#ffffff", .55, tex="wood_honey.jpg")
for i, x in enumerate((-W / 2 + .05, 0, W / 2 - .05)):
    box(f"post_{i+1}", (.08, .08, H - .02), (x, -.06, (H - .02) / 2), root, st, bevel=.005); box(f"foot_{i+1}", (.18, .18, .012), (x, -.06, .006), root, st, bevel=.003)
    prism(f"arm_{i+1}", [(-.10, H - .14), (-D + .08, H + .025), (-D + .08, H + .065), (-.02, H + .02), (-.02, H - .14)], x - .03, x + .03, root, st, plane="yz", bevel=.003, seg=1)
for i, s in enumerate((-1, 1)):
    c = s * (W / 4 - .012)
    box(f"glass_back_{i+1}", (W / 2 - .13, .010, 1.85), (c, -.06, 1.205), root, glass, bevel=0)
    for k, z in enumerate((.255, 2.155)): box(f"rail_{i+1}_{k+1}", (W / 2 - .12, .04, .05), (c, -.06, z), root, st, bevel=.003)
box("post_side", (.06, .06, H - .02), (-W / 2 + .05, -1.02, (H - .02) / 2), root, st, bevel=.005)
box("glass_side", (.010, .88, 1.85), (-W / 2 + .05, -.545, 1.205), root, glass, bevel=0)
for k, z in enumerate((.255, 2.155)): box(f"rail_side_{k+1}", (.04, .88, .05), (-W / 2 + .05, -.545, z), root, st, bevel=.003)
prism("roof", [(.10, H + .000), (-D, H + .070), (-D, H + .125), (-D + .02, H + .135), (.10, H + .075)], -W / 2 - .10, W / 2 + .10, root, st, plane="yz", bevel=.006)
box("roof_light", (W - .8, .10, .012), (0, -.72, H + .030), root, mat("light_warm", "#fff1d6", .5, emit="#ffe3b0", estr=3), bevel=0); root.children[-1].rotation_euler.x = math.radians(-2.6)
for i in range(4): box(f"seat_slat_{i+1}", (1.70, .085, .030), (-.80, -.24 - .10 * i, .465), root, wood, bevel=.006)
for i, x in enumerate((-1.45, -.15)):
    box(f"seat_arm_{i+1}", (.05, .43, .04), (x, -.33, .430), root, st, bevel=.004); box(f"seat_leg_{i+1}", (.05, .05, .41), (x, -.30, .205), root, st, bevel=.004)
# the lit panel on the open side: a line map with stops
X = W / 2 - .05
box("panel_case", (.13, .995, 1.75), (X, -.5975, 1.275), root, st, bevel=.010)
box("panel_leg", (.06, .06, .42), (X, -1.06, .21), root, st, bevel=.004); box("panel_foot", (.16, .16, .012), (X, -1.06, .006), root, st, bevel=.003)
lit = mat("panel_lit", "#fbf8f0", .4, emit="#fff6e2", estr=.55); C = [mat("line_red", "#c8474a", .5), mat("line_blue", "#2f6f9f", .5), mat("line_green", "#4d8a5c", .5)]
for s, n in ((-1, "in"), (1, "out")):
    box(f"panel_face_{n}", (.006, .83, 1.63), (X + s * .0665, -.62, 1.275), root, lit, bevel=0)
    for i, m in enumerate(C):
        y0, z0 = -.92 + .04 * i, .78 + .16 * i; pts = [(y0, z0), (y0 + .22, z0), (y0 + .40, z0 + .30 - .08 * i), (y0 + .40, z0 + .62), (y0 + .58 - .03 * i, z0 + .80)]
        b = bmesh.new()
        for (ya, za), (yb, zb) in zip(pts, pts[1:]):
            L = math.hypot(yb - ya, zb - za); n0 = len(b.verts); bm_box(b, (.003, L + .018, .018), (0, 0, 0)); b.verts.ensure_lookup_table(); t = math.atan2(zb - za, yb - ya)
            for v in b.verts[n0:]: v.co = Matrix.Translation((X + s * (.0705 + .0006 * i), (ya + yb) / 2, (za + zb) / 2)) @ Matrix.Rotation(t, 4, "X") @ v.co
        for ya, za in pts: bm_cyl(b, .017, X + s * .069 if s > 0 else X + s * .0735, X + s * .0735 if s > 0 else X + s * .069, 14, c=(0, ya, za), axis="x")
        from_bm(f"map_{n}_{i+1}", b, root, m, smooth=30)
    letters(f"panel_word_{n}", "BUS", .15, root, C[1], (X + s * .0700, -.62, 1.97), rot=(90, 0, 90 * s), res=6)
    bpy.data.objects[f"panel_word_{n}"].rotation_euler = (0, 0, math.radians(90 * s))
# the bus sign: a blue disc on a pole at the corner by the road, seen from along the road
sx, sy = X + .16, -1.30
cyl("sign_pole", .030, 3.10, (sx, sy, 0), root, galv(), 16); cyl("sign_foot", .09, .012, (sx, sy, 0), root, galv(), 20)
blue_, white_ = mat("sign_blue", "#2466a8", .45), mat("sign_white", "#f4f4f1", .4)
for i, s in enumerate((-1, 1)):
    n = ("in", "out")[i]; at = lambda q: (min(sx + s * q[0], sx + s * q[1]), max(sx + s * q[0], sx + s * q[1])); b = bmesh.new(); bm_cyl(b, .25, *at((.030, .040)), 40, c=(0, sy, 2.80), axis="x"); from_bm(f"sign_rim_{n}", b, root, white_, smooth=40)
    b = bmesh.new(); bm_cyl(b, .232, *at((.030, .043)), 40, c=(0, sy, 2.80), axis="x"); from_bm(f"sign_disc_{n}", b, root, blue_, smooth=40)
    b = bmesh.new(); bm_box(b, (.004, .26, .19), (sx + s * .0445, sy, 2.815)); from_bm(f"sign_bus_{n}", b, root, white_, smooth=0)
    b = bmesh.new(); bm_box(b, (.004, .21, .080), (sx + s * .0475, sy, 2.845)); [bm_cyl(b, .022, *at((.0435, .0480)), 14, c=(0, sy + q, 2.772), axis="x") for q in (-.085, .085)]; from_bm(f"sign_window_{n}", b, root, blue_, smooth=0)
    b = bmesh.new(); [bm_box(b, (.004, .045, .035), (sx + s * .0445, sy + q, 2.705)) for q in (-.085, .085)]; from_bm(f"sign_wheel_{n}", b, root, white_, smooth=0)

finish(a, {
    "02_closeup_seat": dict(direction=(.5, -1, .3), box=((-1.8, -.7, .1), (0, 0, .8)), lens=55),
    "03_panel": dict(direction=(1, -.6, .05), box=((1.7, -1.1, .4), (1.85, -.1, 2.2)), lens=60),
}, hero=(.6, -1, .15))
