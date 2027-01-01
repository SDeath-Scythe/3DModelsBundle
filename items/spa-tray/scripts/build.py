"""A small wooden tray for the spa: warm stones in a stack, a candle, a flower and a bottle of oil."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("spa-tray")
wd = walnut()
prism("tray", rounded_rect(.34, .17, .030, 8), 0, .0120, root, wd, plane="xy", bevel=.003); ring("rim", rounded_rect(.34, .17, .030, 8), rounded_rect(.322, .152, .021, 8), .0122, .0220, root, wd, bevel=.002)
Z = .0122; bm = bmesh.new()
for i, (w, d, h, z) in enumerate(((.088, .070, .028, .0135), (.070, .056, .024, .0370), (.050, .042, .020, .0565))): blob(bm, (w, d, h), (-.095 + .003 * i, .005, Z + z), (0, 3 * i, 35 * i), i, .03, 2.2, 3)
from_bm("stones", bm, root, mat("stone_basalt", "#45464a", .45), smooth=60)
lathe("candle_cup", [(0, 0), (.030, 0), (.033, .003), (.034, .060), (.0318, .060), (.0312, .008), (0, .008)], root, mat("stone_bowl", "#a9a59b", .7), 40, loc=(.015, .020, Z)); cyl("candle", .0308, .036, (.015, .020, Z + .0082), root, mat("wax", "#f5ecd8", .5), 40, bev=.002)
cyl("wick", .0011, .009, (.015, .020, Z + .0440), root, dark(), 8); lathe("flame", [(0, 0), (.0038, .004), (.0046, .009), (.0026, .018), (0, .026)], root, mat("flame", "#ffc46b", .4, emit="#ff9a2e", estr=6), 16, loc=(.015, .020, Z + .0505))
bottle("oil", .085, .028, Z, .019, .100, root, mat("glass_amber", "#7a4a1c", .12, alpha=.85), wd, label=mat("paper_label", "#f2ecdf", .8))
bm = bmesh.new()
petals_at = (.110, -.032, Z + .012)
for ring_, (k, L, e) in enumerate(((5, .034, -18), (5, .027, -46))):
    for i in range(k): t = 360 * (i + .5 * ring_) / k; leaf(bm, L, .024, (petals_at[0] + .004 * math.cos(math.radians(t)), petals_at[1] + .004 * math.sin(math.radians(t)), petals_at[2]), (0, e, t), i, bend=-.35)
from_bm("flower", bm, root, mat("petal_cream", "#fbf3e2", .6, double=True), smooth=60)
bm = bmesh.new(); blob(bm, (.012, .012, .010), (petals_at[0], petals_at[1], petals_at[2] + .006), lump=.1); from_bm("flower_heart", bm, root, mat("petal_yellow", "#e8b84a", .7))
bm = bmesh.new()
for i in range(2): leaf(bm, .050, .020, (.096 - .004 * i, -.036 - .006 * i, Z + .004), (0, -6, 185 + 50 * i), i)
from_bm("leaves", bm, root, mat("leaf_green", "#5d7d55", .6, double=True), smooth=60)
finish(a, {"02_close": dict(direction=(-.2, -1, .7), box=((-.14, -.07, 0), (.14, .07, .1)), lens=80)}, hero=(-.45, -1, .7))
