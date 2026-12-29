"""Round banquet table, 1.5 m across: white cloth on top and a gold pleated skirt down to the floor."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from cloth import *
a = args()
root = start("banquet-table")
gold = mat("fabric_gold", "#c9a86a", .42, normal="linen_n.jpg", nstr=.10, sheen=.35, double=True)
white = mat("fabric_white", "#f7f5f0", .85, normal="linen_n.jpg", nstr=.25)
wood = mat("wood_pine", "#c9a77a", .6)
steel = mat("metal_dark", "#3a3c40", .45, metal=1)
R, H = .750, .750
lathe("table_top", [(0, H - .026), (R - .004, H - .026), (R - .004, H - .0045), (0, H - .0045)], root, wood, 96)
lathe("cloth_top", [(0, H - .0040), (R - .003, H - .0040), (R - .0030, H - .022), (R + .0002, H - .022), (R + .0002, H - .004), (R - .003, H - .0008), (R - .008, H), (0, H)], root, white, 120)
skirt("skirt", outline_circle(R + .0002), .004, H - .010, root, gold, pleat=.085, depth=.045)
lathe("skirt_band", [(R + .0010, H - .034), (R + .0074, H - .034), (R + .0076, H - .010), (R + .0062, H - .0075), (R + .0006, H - .0075), (R + .0010, H - .034)], root, gold, 120)
for i in range(4):
    t = math.pi / 4 + i * math.pi / 2; c, s = math.cos(t), math.sin(t)
    tube(f"leg_{i+1}", [(.44 * c, .44 * s, H - .0262), (.52 * c, .52 * s, .008)], .0125, root, steel, 16)
    lathe(f"foot_{i+1}", [(0, .0005), (.017, .0005), (.017, .012), (0, .012)], root, steel, 16, loc=(.52 * c, .52 * s, 0))
    u = t + math.pi / 2; tube(f"brace_{i+1}", [(.462 * c, .462 * s, .55), (.462 * math.cos(u), .462 * math.sin(u), .55)], .008, root, steel, 12)
finish(a, {
    "02_closeup_skirt": dict(direction=(-.4, -1, .45), box=((-.45, -.78, .45), (.1, -.5, .76)), lens=65),
    "03_foot_of_skirt": dict(direction=(-.4, -1, .25), box=((-.4, -.78, 0), (.1, -.5, .28)), lens=65),
}, hero=(-.6, -1, .45))
