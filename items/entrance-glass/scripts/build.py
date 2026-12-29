"""Glass hotel entrance, 2.4 m wide: two doors that open, two side panels and a glass strip on top. The room face of the frame is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H = 2.40, 2.70
F, FD = .060, .100                      # frame bar, frame depth
DW, DH = .80, 2.15                      # one door leaf
G = .010

a = args()
root = start("entrance-glass")
metal = mat("metal_bronze", "#5a4a3c", .35, metal=1)
steel = mat("metal_silver", "#cfcfce", .22, metal=1)
glass = mat("glass_clear", "#dbe8e6", .02, alpha=.16)
y = FD / 2
def bar(n, x0, x1, z0, z1, d=FD, m=metal, p=None, yy=None): return box(n, (x1 - x0, d, z1 - z0), ((x0 + x1) / 2, y if yy is None else yy, (z0 + z1) / 2), root, m, bevel=.0020, uv=.4, parent=p)
bar("frame_left", -W / 2, -W / 2 + F, 0, H); bar("frame_right", W / 2 - F, W / 2, 0, H)
bar("frame_top", -W / 2 + F + .0004, W / 2 - F - .0004, H - F, H)
for sx, s in ((-1, "left"), (1, "right")):
    x0, x1 = sorted((sx * (DW + .004), sx * (DW + .004 + F * .8)))
    bar(f"post_{s}", x0, x1, 0, H - F - .0004)
    a0, a1 = sorted((sx * (DW + .004 + F * .8 + .0004), sx * (W / 2 - F - .0004)))
    bar(f"side_rail_{s}_low", a0, a1, 0, .10); bar(f"side_rail_{s}_top", a0, a1, DH + .010, DH + .010 + F)
    box(f"side_glass_{s}", (a1 - a0 + .006, G, DH - .084), ((a0 + a1) / 2, y, .1005 + (DH - .091) / 2), root, glass, bevel=0)
    box(f"top_glass_{s}", (a1 - a0 + .006, G, H - F - DH - F - .004), ((a0 + a1) / 2, y, (DH + .010 + F + H - F) / 2), root, glass, bevel=0)
bar("transom", -DW - .0036, DW + .0036, DH + .010, DH + .010 + F)
box("top_glass_middle", (2 * DW + .014, G, H - F - DH - F - .004), (0, y, (DH + .010 + F + H - F) / 2), root, glass, bevel=0)
bar("threshold", -DW - .0036, DW + .0036, 0, .008, d=FD - .004, m=steel)
for sx, s in ((-1, "left"), (1, "right")):
    p = empty(f"door_{s}", root, (sx * DW, y + .0225, 0)); L = -sx               # hinge line
    def leaf(n, u0, u1, z0, z1, d=.045, m=metal, yy=-.0225):
        a0, a1 = sorted((L * u0, L * u1)); return box(f"door_{s}_{n}", (a1 - a0, d, z1 - z0), ((a0 + a1) / 2, yy, (z0 + z1) / 2), root, m, bevel=.0015, uv=.4, parent=p)
    B = .055
    leaf("stile_hinge", .002, B, .012, DH); leaf("stile_lock", DW - .0025 - B, DW - .0025, .012, DH)
    leaf("rail_low", B + .0004, DW - B - .0029, .012, .125); leaf("rail_top", B + .0004, DW - B - .0029, DH - B, DH)
    leaf("glass", B - .004, DW - B + .001, .122, DH - B + .004, d=G, m=glass)
    xh = L * (DW - .0025 - B / 2)
    for q, yy in (("in", -.060), ("out", .060)):
        o = cyl(f"door_{s}_handle_{q}", .0125, .90, (xh, yy - .0225, .75), root, steel, 24, bev=.002, parent=p)
        for k, z in enumerate((.85, 1.55)):
            b2 = bmesh.new(); bm_cyl(b2, .0075, *sorted((math.copysign(.0229, yy), yy - math.copysign(.0118, yy))), 16, axis="y"); from_bm(f"door_{s}_handle_{q}_fixing_{k+1}", b2, root, steel, loc=(xh, -.0225, z), parent=p)

finish(a, {
    "02_closeup_handles": dict(direction=(-.5, -1, .2), box=((-.25, -.05, .7), (.25, .1, 1.7)), lens=60),
    "03_top_corner": dict(direction=(-.6, -1, -.1), box=((-1.2, 0, 2.0), (-.6, .1, 2.7)), lens=65),
}, hero=(-.55, -1, .2))
