"""Three tier white tea trolley on castors with a steel handle at each end."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = .78, .42, .92

a = args()
root = start("tea-trolley")
white = mat("laminate_white", "#f2f0ec", .35)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
black = mat("rubber_black", "#1c1b1a", .6)
grey = mat("plastic_grey", "#7d7f80", .5)
X, Y = W / 2 - .024, D / 2 - .024
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    cyl(f"post_{i+1}", .0125, H - .090 - .040, (sx * X, sy * Y, .090), root, steel, 24)
    c = empty(f"castor_{i+1}", root, (sx * X, sy * Y, 0)); c.rotation_euler = (0, 0, math.radians((20, -35, 60, 10)[i]))
    lathe(f"castor_{i+1}_plate", [(0, .0895), (.0165, .0895), (.0165, .0840), (.0110, .0790), (.0, .0790)][::-1], root, grey, 24, parent=c)
    for s in (-1, 1): prism(f"castor_{i+1}_fork_{'ab'[s > 0]}", [(-.012, .0785), (.012, .0785), (.034, .036), (.028, .024), (.018, .024), (.010, .040)], s * .0130 - .0015, s * .0130 + .0015, root, grey, bevel=.0005, parent=c)
    lathe(f"castor_{i+1}_wheel", [(0, -.0100), (.030, -.0100), (.0318, -.0080), (.0320, 0), (.0318, .0080), (.030, .0100), (0, .0100)], root, black, 32, axis="y", loc=(.022, 0, .0320), parent=c)
    cyl(f"castor_{i+1}_axle", .0040, .0320, (.022, -.0160, .0320), root, steel, 12, axis="y", parent=c)
for k, z in enumerate((.17, .50, H - .115)):
    box(f"tray_{k+1}", (W - .080, D - .010, .018), (0, 0, z), root, white, bevel=.003, seg=3)
    for sx in (-1, 1): box(f"tray_{k+1}_end_{'ab'[sx > 0]}", (.0245, D - .068, .018), (sx * (W / 2 - .0274), 0, z), root, white, bevel=.002)
    if k == 2:
        for sy, s in ((-1, "front"), (1, "back")): box(f"tray_{k+1}_rim_{s}", (W - .082, .010, .038), (0, sy * (D / 2 - .0110), z + .0282), root, white, bevel=.003, seg=3)
    else:
        for sy, s in ((-1, "front"), (1, "back")):
            bm = bmesh.new(); bm_cyl(bm, .004, -(W / 2 - .034), W / 2 - .034, 12, axis="x"); from_bm(f"rail_{k+1}_{s}", bm, root, steel, loc=(0, sy * Y, z + .070))
for sx, s in ((-1, "left"), (1, "right")):
    bend = [(1 - math.cos(math.radians(9 * q)), math.sin(math.radians(9 * q))) for q in range(11)]        # 35 mm quarter circle
    side = [Vector((sx * (X + .016 * c), -Y + .035 * c, H - .035 + .035 * u)) for c, u in bend]
    pts = [Vector((sx * X, -Y, H - .0395))] + side + [Vector((v.x, -v.y, v.z)) for v in side[::-1]] + [Vector((sx * X, Y, H - .0395))]
    tube(f"handle_{s}", pts, .0110, root, steel, 16)

finish(a, {
    "02_closeup_handle": dict(direction=(-.8, -1, .6), box=((-.41, -.21, .75), (-.1, .1, .93)), lens=70),
    "03_castor": dict(direction=(-.6, -1, .35), box=((-.42, -.24, 0), (-.25, -.1, .2)), lens=70),
}, hero=(-.6, -1, .45))
