"""Small dark round side table for the lobby."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R, H = .25, .50

a = args()
root = start("side-table")
wood = mat("wood_dark", "#5b4336", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.08, coat=.15)
black = mat("metal_black", "#1e1c1b", .4, metal=.6)
cyl("top", R, .026, (0, 0, H - .026), root, wood, 96, bev=.004, uv=.9, grain="y")
lathe("top_plate", [(0, H - .0335), (.090, H - .0335), (.092, H - .031), (.092, H - .0263), (0, H - .0263)], root, black, 48)
lathe("column", [(0, .0225), (.0230, .0225), (.0190, .060), (.0165, .20), (.0165, H - .10), (.0200, H - .050), (.0250, H - .0338), (0, H - .0338)], root, black, 40)
lathe("base", [(0, 0), (.166, 0), (.170, .003), (.170, .007), (.160, .0110), (.080, .0170), (.030, .0220), (0, .0222)], root, black, 72)

finish(a, {
    "02_closeup_top": dict(direction=(-.5, -1, .6), box=((-.26, -.26, .44), (.05, 0, .51)), lens=65),
    "03_base": dict(direction=(-.4, -1, .6), box=((-.18, -.18, 0), (.18, .18, .12)), lens=65),
}, hero=(-.5, -1, .5))
