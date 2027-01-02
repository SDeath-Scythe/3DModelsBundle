"""Cups without handles stacked in three towers on a small tray, beside a pile of saucers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("cup-stack")
M = [(mat("cup_sand", "#cdb596", .5, tex="speckle.jpg"), "sand"), (mat("cup_white", "#f3efe7", .45), "white"), (mat("cup_sage", "#9aa590", .5), "sage")]
top("tray", rounded_rect(.440, .150, .030, 8), 0, .010, root, walnut(), bevel=.003)
C = [(0, .006), (.021, .006), (.021, 0), (.026, 0), (.0300, .006), (.0340, .026), (.0395, .070), (.0395, .0725), (.0375, .0730), (.0365, .0720), (.0313, .0270), (.0270, .0102), (.0210, .0092), (0, .0092)]
for i, ((m, n), k_) in enumerate(zip(M, (6, 5, 4))):
    x = -.155 + i * .096; z = .0102
    for j in range(k_): lathe(f"cup_{n}_{j+1}", C, root, m, 40, (x, 0, z + .0270 * j), uv=.2)
S = [(0, .0030), (.020, .0030), (.022, 0), (.028, 0), (.034, .0040), (.050, .0090), (.0580, .0120), (.0585, .0132), (.0575, .0140), (.0480, .0118), (.0320, .0070), (.0280, .0062), (0, .0062)]
for j in range(8): lathe(f"saucer_{j+1}", S, root, M[(0, 0, 1, 1, 1, 2, 2, 2)[j]][0], 44, (.147, 0, .0102 + .0064 * j), uv=.2)
finish(a, {"02_closeup_rims": dict(direction=(-.5, -1, .6), box=((-.2, -.045, .12), (0, .045, .23)), lens=70),
           "03_closeup_saucers": dict(direction=(-.2, -1, .4), box=((.08, -.06, 0), (.21, .06, .08)), lens=70)}, hero=(-.45, -1, .40))
