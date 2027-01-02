"""Four glass syrup bottles in a row, with pumps and paper labels for vanilla, caramel, hazelnut and rose."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("syrup-bottles")
g = sheer(.12); pa = mat("paper_white", "#f6efe0", .75); k = mat("pump_black", "#232324", .5); ink = mat("print_ink", "#3a2a22", .7)
for i, (n, c, t) in enumerate((("vanilla", "#e3c37a", "VANILLA"), ("caramel", "#a8642a", "CARAMEL"), ("hazelnut", "#7a4a2a", "HAZELNUT"), ("rose", "#d98a96", "ROSE"))):
    x = (i - 1.5) * .098; L = (x, 0, 0)
    lathe(f"bottle_{n}", [(0, .004), (.018, .003), (.032, 0), (.0365, .003), (.0378, .010), (.0378, .165), (.0350, .182), (.0240, .205), (.0160, .226), (.0145, .240), (.0145, .262), (.0165, .264), (.0165, .270), (.0125, .270), (.0125, .240), (.0140, .226), (.0220, .204), (.0330, .181), (.0355, .164), (.0355, .012), (.0300, .008), (0, .008)], root, g, 40, L)
    f = (.165, .140, .152, .145)[i]; lathe(f"syrup_{n}", [(0, .0084), (.0298, .0084), (.0351, .0123), (.0351, f - .002), (.0346, f), (0, f)], root, mat(f"syrup_{n}", c, .1, alpha=.92), 40, L)
    lathe(f"label_{n}", [(.0379, .045), (.0384, .045), (.0384, .125), (.0379, .125), (.0379, .045)], root, pa, 40, L)
    ob = solid(f"word_{n}", t, .0170, .0006, root, ink, (0, 0, .0870)); wrap(ob, .0386); ob.location.x = x
    for j, z in enumerate((.112, .060)): lathe(f"label_line_{n}_{j+1}", [(.0383, z), (.0388, z), (.0388, z + .0016), (.0383, z + .0016), (.0383, z)], root, ink, 40, L)
    lathe(f"collar_{n}", [(0, .2702), (.0195, .2702), (.0205, .2730), (.0205, .2900), (.0170, .2930), (.0095, .2960), (.0095, .3050), (0, .3050)], root, k, 24, L, smooth=35)
    P = empty(f"pump_{i+1}", root, L); lathe(f"pump_rod_{n}", [(0, .3054), (.0050, .3054), (.0050, .3320), (0, .3320)], root, steel(), 16, parent=P)
    lathe(f"pump_head_{n}", [(0, .3322), (.0110, .3322), (.0125, .3340), (.0125, .3430), (.0095, .3470), (0, .3480)], root, k, 24, parent=P); tube(f"pump_spout_{n}", smooth_path([(0, -.006, .3385), (0, -.034, .3390), (0, -.050, .3360), (0, -.056, .3240)], 4), [.0052] * 9 + [.0044] * 4, root, k, 12, parent=P)
    tube(f"dip_tube_{n}", [(x, 0, .020), (x, 0, .2698)], .0028, root, g, 8)
finish(a, {"02_closeup_pump": dict(direction=(-.5, -1, .3), box=((-.19, -.06, .25), (-.03, .03, .35)), lens=70),
           "03_closeup_labels": dict(direction=(-.2, -1, .15), box=((-.19, -.04, .03), (0, .04, .15)), lens=70)}, hero=(-.4, -1, .28))
