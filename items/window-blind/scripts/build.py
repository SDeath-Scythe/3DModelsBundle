"""Slatted blind for a narrow window: grey and cream slats in turn, cords, a turning rod and a pull cord.
Wall side is y = 0, the bottom bar hangs at z = 0. Every slat has its own pivot, so they can all tilt shut."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
W, H = .580, 2.250                                         # slat length, whole height
SL, PITCH, TILT = .050, .0340, 32                          # slat width, distance between slats, tilt in degrees
Y = -.040                                                  # middle line of the slats
a = args()
root = start("window-blind")
grey = mat("slat_grey", "#4b4d52", .45, coat=.15)
cream = mat("slat_cream", "#e6dcc2", .5)
white = mat("metal_cream", "#ddd4bd", .42)
cord = mat("cord_cream", "#e9e1cc", .85)
clear = mat("plastic_clear", "#e6eef0", .1, alpha=.45)
steel = mat("metal_silver", "#cfcfce", .3, metal=1)
box("head_rail", (W + .010, .056, .042), (0, Y, H - .021), root, white, bevel=.003)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"head_cap_{s}", (.004, .060, .046), (sx * (W / 2 + .0072), Y, H - .021), root, white, bevel=.0012)
    box(f"wall_bracket_{s}", (.026, -Y - .0281, .036), (sx * (W / 2 - .06), (Y + .0281) / 2, H - .021), root, steel, bevel=.001)
z0, zt = .046, H - .068
n = int((zt - z0) / PITCH); PITCH = (zt - z0) / n
LAD = (-W / 2 + .085, 0, W / 2 - .085)
# one slightly curved slat, shared by every row of its colour
m_ = 8; T = .0026
def slat_mesh():
    bm = bmesh.new(); up, dn = [], []
    for i in range(m_ + 1):
        u = 2 * i / m_ - 1; y, z = u * SL / 2, -.0028 * u * u
        up.append([bm.verts.new((x, y, z + T / 2)) for x in (-W / 2, W / 2)]); dn.append([bm.verts.new((x, y, z - T / 2)) for x in (-W / 2, W / 2)])
    for i in range(m_):
        bm.faces.new((up[i][0], up[i][1], up[i + 1][1], up[i + 1][0])); bm.faces.new((dn[i][0], dn[i + 1][0], dn[i + 1][1], dn[i][1]))
        for k in (0, 1): bm.faces.new((up[i][k], up[i + 1][k], dn[i + 1][k], dn[i][k]) if k == 0 else (up[i][k], dn[i][k], dn[i + 1][k], up[i + 1][k]))
    for i in (0, m_): bm.faces.new((up[i][0], dn[i][0], dn[i][1], up[i][1]) if i == 0 else (up[i][0], up[i][1], dn[i][1], dn[i][0]))
    return bm
me = {}; pivots = []
for r in range(n + 1):
    z = z0 + r * PITCH; p = empty(f"slat_{r+1:02d}", root, (0, Y, z))
    k = r % 2
    if k not in me: me[k] = from_bm(f"slat_{r+1:02d}_board", slat_mesh(), root, (grey, cream)[k], parent=p, smooth=40, uv=.5).data
    else: link(bpy.data.objects.new(f"slat_{r+1:02d}_board", me[k]), root, None, None, p)
    # the strings under the slat hang on its pivot, so they tilt with it
    bm = bmesh.new()
    for x in LAD: bm_tube(bm, [(x, -(.0309 if r else .0260), -.0053), (x, .0264, -.0053)], .0006, 5)
    from_bm(f"slat_{r+1:02d}_strings", bm, root, cord, parent=p, smooth=60)
    p.rotation_euler.x = math.radians(TILT)                # room edge down: the grey side faces the room
    pivots.append(p.name)
box("bottom_bar", (W, .050, .018), (0, Y, .0092), root, white, bevel=.003)
c, s_ = math.cos(math.radians(TILT)), math.sin(math.radians(TILT))
cords = {}
for sy, t in ((-1, "front"), (1, "back")):                 # upright strings, just clear of the slats' edges. They move in when the slats shut
    cords[t] = empty(f"ladder_{t}", root, (0, Y + sy * (SL / 2 * c + (.0022 if sy < 0 else .0040)), 0))
    for i, x in enumerate(LAD): tube(f"ladder_{t}_{i+1}", [(x, 0, .0186), (x, 0, H - .0424)], .0008, root, cord, 6, parent=cords[t])
# turning rod on the left, pull cord with a wooden drop on the right
xr = -W / 2 + .045
tube("rod_hook", [(xr, Y - .0285, H - .024), (xr, Y - .040, H - .026), (xr, Y - .042, H - .036), (xr, Y - .042, H - .052)], .0016, root, steel, 8)
cyl("rod", .0040, .80, (xr, Y - .042, H - .850), root, clear, 6)
lathe("rod_grip", [(0, 0), (.0052, 0), (.0062, .004), (.0056, .060), (.0044, .066), (0, .066)], root, clear, 16, loc=(xr, Y - .042, H - .9162))
xc = W / 2 - .045
for i, dx in enumerate((-.0025, .0025)): tube(f"pull_cord_{i+1}", [(xc + dx, Y - .0285, H - .034), (xc + dx, Y - .0345, H - .040), (xc + dx * .9, Y - .0355, H - .06), (xc + dx * .5, Y - .0355, 1.16), (xc + dx * .3, Y - .0355, 1.075)], .0010, root, cord, 8)
lathe("cord_drop", [(0, 0), (.0070, 0), (.0085, .004), (.0082, .012), (.0048, .036), (.0036, .044), (0, .044)], root, white, 24, loc=(xc, Y - .0355, 1.034))
import json
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "item.json"); J = json.load(open(P))
mv = [dict(label="Tilt the slats shut", back="Tilt the slats open", node=pivots, turn=[74 - TILT, 0, 0], also=[dict(node="ladder_front", slide=[0, 0, -.016]), dict(node="ladder_back", slide=[0, 0, .0118])])]
if J["moves"] != mv: J["moves"] = mv; json.dump(J, open(P, "w"), indent=1, ensure_ascii=False)
finish(a, {
    "02_closeup_slats": dict(direction=(-.5, -1, .20), box=((-.30, -.08, 1.95), (.02, 0, 2.25)), lens=70),
    "03_bottom": dict(direction=(.5, -1, .35), box=((0, -.08, 0), (.30, 0, .28)), lens=70),
}, hero=(-.5, -1, .12))
