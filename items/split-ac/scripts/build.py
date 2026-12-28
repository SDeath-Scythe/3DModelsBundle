"""Wall mounted split air conditioner: white shell, dark air outlet with louvres, display and pipe cover. Back on y = 0, origin at the bottom middle."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, D = .90, .295, .215

a = args()
root = start("split-ac")
white = mat("plastic_white", "#efeeea", .32)
dark = mat("plastic_dark", "#232425", .5)
louvre = mat("plastic_louvre", "#3a3c3f", .4)
grey = mat("plastic_grey", "#6e7173", .5)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
led = mat("light_display", "#d7f0ff", .3, emit="#bfe8ff", estr=1.6)

# side profile (y, z), front is -y
def arc(c, r, a0, a1, n=8): return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
body = [(0, .006), (0, H - .012)] + [(-.030, H - .012)] + arc((-D + .062, H - .062), .050, 90, 172) + [(-D + .011, .110), (-D + .011, .100), (-D + .006, .078), (-D + .030, .064), (-.085, .006)]
prism("shell_back", body, -W / 2 + .016, W / 2 - .016, root, dark, plane="yz", bevel=.001, smooth=30)
# outer skin: front panel and top as one curved sheet with thickness
outer = [(-.004, H)] + [(-.030, H)] + arc((-D + .054, H - .054), .054, 90, 174, 10) + [(-D, .105)]
def sheet(n, line, t, x0, x1, m, bev=.0008):
    P = [Vector((p[0], p[1])) for p in line]; inn = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); inn.append((p.x + d.y * -t, p.y + d.x * t))
    return prism(n, [tuple(p) for p in P] + inn[::-1], x0, x1, root, m, plane="yz", bevel=bev, smooth=30)
cen = Vector((-D / 2, H / 2))
t = -.0035 if (Vector((outer[0][0] - (Vector(outer[1]) - Vector(outer[0])).normalized().y * .0035, outer[0][1] + (Vector(outer[1]) - Vector(outer[0])).normalized().x * .0035)) - cen).length > (Vector(outer[0]) - cen).length else .0035
sheet("front_panel", outer, t, -W / 2 + .0145, W / 2 - .0145, white)
# end caps
cap = [(0, 0), (0, H + .001), (-.030, H + .001)] + arc((-D + .054, H - .053), .055, 90, 174, 10) + [(-D - .001, .104), (-D - .001, .072), (-D + .006, .060), (-.104, 0)]
for sx, s in ((-1, "left"), (1, "right")):
    x0, x1 = sorted((sx * (W / 2 - .014), sx * W / 2))
    prism(f"end_cap_{s}", cap, x0, x1, root, white, plane="yz", bevel=.003, seg=3, smooth=35)
# air outlet: two flaps on their own pivots, with fins behind
for i, (y, z, w, an) in enumerate(((-.2085, .0665, .052, -30), (-.1560, .0362, .058, -30))):
    p = empty(f"flap_{i+1}", root, (0, y, z)); p.rotation_euler = (math.radians(an), 0, 0)
    prism(f"flap_{i+1}_blade", [(0, 0), (w * .5, -.0050), (w, -.004), (w, -.0012), (w * .5, -.0018), (0, .003)], -W / 2 + .020, W / 2 - .020, root, louvre, plane="yz", bevel=.0006, parent=p, smooth=40)
bm = bmesh.new()
for i in range(24):
    x = -W / 2 + .045 + i * (W - .09) / 23
    vs = {v for f in bm_box(bm, (.0014, .108, .010), (0, 0, 0)) for v in f.verts}
    M = Matrix.Translation((x, -.1420, .0350)) @ Matrix.Rotation(math.radians(-30), 4, "X")
    for v in vs: v.co = M @ v.co
from_bm("fins", bm, root, grey, smooth=0)
# seam line, display, badge-free front
box("panel_seam", (W - .034, .0012, .0022), (0, -D - .0002, .1290), root, grey, bevel=0)
bm = bmesh.new()                                   # 22, as lit bars
S = .0016
def seg(cx, on, w=.011, h=.020):
    P_ = {"a": (0, h / 2, 1), "g": (0, 0, 1), "d": (0, -h / 2, 1), "b": (w / 2, h / 4, 0), "c": (w / 2, -h / 4, 0), "f": (-w / 2, h / 4, 0), "e": (-w / 2, -h / 4, 0)}
    for k in on:
        dx, dz, hz = P_[k]; bm_box(bm, (w - S * 1.2, .0006, S) if hz else (S, .0006, h / 2 - S * 1.2), (cx + dx, 0, dz))
seg(-.009, "abged"); seg(.009, "abged")
from_bm("display", bm, root, led, loc=(.33, -D - .0003, .165), smooth=0)
# top grille, pipe cover to the wall
bm = bmesh.new()
for i in range(9): bm_box(bm, (W - .10, .0050, .0010), (0, -.040 - i * .0125, H + .0006))
from_bm("top_grille", bm, root, dark, smooth=0)

finish(a, {
    "02_closeup_outlet": dict(direction=(-.5, -1, -.35), box=((.10, -.23, .0), (.47, -.1, .19)), lens=70),
    "03_top_and_side": dict(direction=(.8, -1, .7), box=((.12, -.22, .12), (.46, 0, .3)), lens=70),
}, hero=(-.5, -1, -.12), lift=1.6)
