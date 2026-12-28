"""Small round table: walnut top on a chrome column with a flat disc base."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R, H = .35, .72
TOP = .025

a = args()
root = start("round-table")
walnut = mat("wood_walnut", "#ffffff", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25, coat=.15)
edge = mat("wood_edge", "#4a2c1b", .5)
chrome = mat("metal_chrome", "#b9bcbf", .13, metal=1)
black = mat("plastic_black", "#1d1b1a", .5)

cyl("top", R - .0015, TOP - .001, (0, 0, H - TOP + .0005), root, walnut, 96, bev=.002, uv=.9, grain="y")
lathe("top_edge", [(R - .0014, H - TOP + .001), (R + .0004, H - TOP + .002), (R + .0004, H - .002), (R - .0014, H - .001)], root, edge, 96)
lathe("top_plate", [(0, H - TOP - .007), (.110, H - TOP - .007), (.112, H - TOP - .005), (.112, H - TOP), (0, H - TOP)], root, black, 48)
lathe("column", [(0, .016), (.0300, .016), (.0300, H - TOP - .0075), (0, H - TOP - .0075)], root, chrome, 48)
lathe("column_collar", [(.0301, .0165), (.058, .0165), (.056, .021), (.046, .026), (.036, .036), (.0325, .050), (.0301, .052)], root, chrome, 48)
lathe("base", [(0, .003), (.205, .003), (.2095, .005), (.210, .0085), (.206, .0115), (.15, .0148), (.06, .0160), (0, .0160)], root, chrome, 96)
lathe("base_pad", [(0, 0), (.200, 0), (.200, .003), (0, .003)], root, black, 64)
for i in range(4):
    t = math.pi / 4 + i * math.pi / 2
    cyl(f"screw_{i+1}", .0055, .003, (.088 * math.cos(t), .088 * math.sin(t), H - TOP - .0095), root, chrome, 16, bev=.0006)

finish(a, {
    "02_closeup_top": dict(direction=(-.5, -1, .5), box=((-.36, -.36, .66), (0, -.1, .73)), lens=65),
    "03_base": dict(direction=(-.4, -1, .6), box=((-.22, -.22, 0), (.22, .22, .16)), lens=65),
}, hero=(-.5, -1, .5))
