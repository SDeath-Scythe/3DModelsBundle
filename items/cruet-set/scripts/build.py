"""Table cruet set: salt, pepper and toothpicks in a steel stand with a carrying loop."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("cruet-set")
steel = mat("metal_silver", "#cfcfce", .18, metal=1)
glass = mat("glass_clear", "#f3f8f6", .05, alpha=.12, double=True, coat=.5)
salt = mat("salt", "#f7f6f2", .9)
pepper = mat("pepper", "#3a332d", .95)
hole = mat("plastic_black", "#191818", .6)
wood = mat("wood_pale", "#e0c391", .75)
POS = [(-.041, .008), (0, -.012), (.041, .008)]
def oval(w, h, z): return [Vector((w * math.cos(t), h * math.sin(t), z)) for t in (2 * math.pi * i / 64 for i in range(64))]
loft("stand_tray", [oval(.0740, .0420, 0), oval(.0755, .0435, .0010), oval(.0765, .0445, .0070), oval(.0757, .0437, .0076), oval(.0745, .0425, .0068), oval(.0732, .0412, .0026)], root, steel, smooth=45)
cyl("stand_rod", .0019, .1200, (0, .026, .0022), root, steel, 14)
tube("stand_loop", [Vector((.0165 * math.sin(t), .026, .1385 - .0165 * math.cos(t))) for t in (2 * math.pi * i / 40 for i in range(40))], .0019, root, steel, 10, closed=True)
tube("stand_ring", [Vector((.0660 * math.cos(t), .0050 + .0345 * math.sin(t), .034)) for t in (2 * math.pi * i / 72 for i in range(72))], .0014, root, steel, 8, closed=True)
for sx in (-1, 1): cyl(f"stand_post_{'left' if sx < 0 else 'right'}", .0014, .0312, (sx * .0660, .0050, .0024), root, steel, 10)
def shaker(n, x, y, m, fill, holes):
    P = empty(n, root, (x, y, .0028))
    lathe(n + "_glass", [(0, 0), (.0165, 0), (.0178, .0012), (.0180, .010), (.0160, .046), (.0150, .0545), (.0138, .0550), (.0146, .046), (.0164, .010), (.0160, .0045), (0, .0040)], root, glass, 48, parent=P, smooth=45)
    rf = .0162 - .0018 * (fill - .010) / .036
    lathe(n + "_fill", [(0, .0043), (.0157, .0048), (.0160, .010), (rf, fill), (rf * .5, fill + .0012), (0, fill + .0004)], root, m, 48, parent=P, smooth=45)
    lathe(n + "_cap", [(0, .0555), (.0153, .0550), (.0166, .0470), (.0173, .0474), (.0170, .0560), (.0165, .0640), (.0150, .0690), (.0100, .0722), (0, .0735)], root, steel, 48, parent=P, smooth=45)
    bm = bmesh.new()
    for i in range(holes):
        t = 2 * math.pi * i / max(holes - 1, 1); r = 0 if i == holes - 1 else .0060
        bm_cyl(bm, .0010, .0722 if r else .0733, .0730 if r else .0736, 10, c=(r * math.cos(t), r * math.sin(t), 0))
    from_bm(n + "_holes", bm, root, hole, parent=P)
shaker("salt", *POS[0], salt, .040, 6); shaker("pepper", *POS[2], pepper, .036, 4)
P = empty("toothpicks", root, (*POS[1], .0028))
lathe("toothpick_glass", [(0, 0), (.0135, 0), (.0146, .0010), (.0160, .0400), (.0156, .0406), (.0151, .0400), (.0134, .0040), (0, .0036)], root, glass, 48, parent=P, smooth=45)
bm = bmesh.new()
import random; random.seed(4)
for i in range(46):
    t, r = 2.39996 * i, .0108 * math.sqrt(i / 46); q = Vector((r * math.cos(t), r * math.sin(t), .0040)); e = Vector((q.x * 1.16, q.y * 1.16, .0600 + random.uniform(-.0015, .0025)))
    bm_tube(bm, [q, q.lerp(e, .93), e], .00095, 6)
from_bm("toothpicks_wood", bm, root, wood, parent=P)
finish(a, {
    "02_closeup_caps": dict(direction=(-.4, -1, .75), box=((-.062, -.03, .05), (.062, .03, .078)), lens=80),
    "03_toothpicks": dict(direction=(.3, -1, .5), box=((-.02, -.03, 0), (.02, .006, .066)), lens=80),
}, hero=(-.5, -1, .45))
