"""Cedar window box with a star lattice and two small shutters that open. It hangs on the gallery wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("lattice-screen")
w = cedar(); dark = mat("wood_walnut", "#ffffff", .5, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.4); br = mat("brass", "#b98a3e", .28, metal=1); W, H, D = 1.10, 1.50, .24
box("back", (W - .02, .010, H - .02), (0, -.007, H / 2), root, mat("shade", "#241b14", .9), bevel=0)
for n, s, c in (("sill", (W + .10, D + .05, .050), (0, -(D + .05) / 2, .025)), ("top", (W + .12, D + .07, .045), (0, -(D + .07) / 2, H - .0225)), ("top_step", (W + .05, D + .03, .035), (0, -(D + .03) / 2, H - .062)), ("sill_step", (W + .04, D + .02, .030), (0, -(D + .02) / 2, .065))): box(n, s, c, root, w, bevel=.007, uv=.8, grain="x")
z0, z1 = .080, H - .080; P = .055
for sx in (-1, 1):
    box(f"post_front_{'left' if sx < 0 else 'right'}", (P, P, z1 - z0), (sx * (W - P) / 2, -D + P / 2, (z0 + z1) / 2), root, w, bevel=.005, uv=.8); box(f"post_back_{'left' if sx < 0 else 'right'}", (P, .040, z1 - z0), (sx * (W - P) / 2, -.020, (z0 + z1) / 2), root, w, bevel=.005, uv=.8)
    for j in range(24): z = z0 + (z1 - z0) * (j + .5) / 24; cyl(f"side_bar_{'left' if sx < 0 else 'right'}_{j+1}", .010, D - P - .030, (sx * (W / 2 - .026), -D + P - .002, z), root, dark, 10, axis="y")
for z, n in ((.430, "low"), (1.090, "high")): box("rail_" + n, (W - 2 * P + .004, .040, .045), (0, -D + .026, z), root, w, bevel=.004, uv=.8, grain="x")
Y = -D + .026; IW = W / 2 - P
star_grille("lattice_low", -IW, IW, z0, .410, Y, .220, .0115, .014, root, dark); star_grille("lattice_high", -IW, IW, 1.112, z1, Y, .220, .0115, .014, root, dark)
S0, S1 = .4535, 1.0665; sw = IW - .003
for sd, n in ((-1, "left"), (1, "right")):
    pv = empty("shutter_" + n, root, (sd * IW, -D + .006, 0)); X = lambda u: -sd * u; f = .036; yy = .016
    for nm, u0, u1, a0, a1 in (("hinge", .002, .002 + f, S0, S1), ("meet", sw - f, sw, S0, S1), ("low", f, sw - f, S0, S0 + f), ("high", f, sw - f, S1 - f, S1)): box(f"shutter_{n}_{nm}", (u1 - u0, .026, a1 - a0), (X((u0 + u1) / 2), yy, (a0 + a1) / 2), root, w, bevel=.003, uv=.8, parent=pv)
    xa, xb = sorted((X(f), X(sw - f))); star_grille(f"shutter_{n}_lattice", xa, xb, S0 + f, S1 - f, yy, .220, .0115, .012, root, dark, parent=pv)
    lathe(f"knob_{n}", [(0, 0), (.006, 0), (.006, .008), (.012, .014), (.012, .020), (.006, .026), (0, .027)], root, br, 20, loc=(X(sw - f / 2), .0035, .76), smooth=50, parent=pv).rotation_euler = (math.radians(90), 0, 0)
    for z in (S0 + .08, S1 - .08): cyl(f"hinge_{n}_{int(z*100)}", .005, .050, (0, -.001, z - .025), root, br, 12, parent=pv)
for i, x in enumerate((-.40, .40)): prism(f"bracket_{i+1}", [(0, 0), (-.20, 0), (-.20, -.030), (-.10, -.070), (-.045, -.160), (0, -.185)], x - .030, x + .030, root, w, plane="yz", bevel=.004, uv=.8)
for o in root.children: o.location.z += .185
finish(a, {"02_lattice": dict(direction=(-.4, -1, .1), box=((-.4, -.25, .7), (.3, -.1, 1.3)), lens=70), "03_side": dict(direction=(-1, -.7, -.15), box=((-.6, -.3, 0), (.1, 0, .9)), lens=60)}, hero=(-.6, -1, .15))
