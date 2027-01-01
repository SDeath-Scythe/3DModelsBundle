"""A steel cocktail shaker in three parts: cup, strainer top and cap. 0.09 m wide, 0.245 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("cocktail-shaker")
st = steel()
lathe("cup", [(0, 0), (.0290, 0), (.0305, .0015), (.0330, .020), (.0420, .120), (.0440, .1480), (.0445, .1500), (0, .1500)], root, st, 72, smooth=50)
lathe("cup_lines", [(.0436, .1380), (.0442, .1382), (.0444, .1400), (.0442, .1418), (.0437, .1420), (.0436, .1380)], root, brass(), 72)
t = empty("top", root, (0, 0, .1504)); lathe("strainer", [(0, 0), (.0440, 0), (.0446, .0015), (.0444, .006), (.0400, .0190), (.0300, .0330), (.0235, .0400), (.0225, .0440), (0, .0440)], root, st, 72, smooth=50, parent=t)
c = empty("cap", root, (0, 0, .0443), parent=t); lathe("cap_body", [(0, 0), (.0236, 0), (.0242, .0015), (.0238, .0220), (.0205, .0400), (.0160, .0475), (.0080, .0505), (0, .0510)], root, st, 64, smooth=50, parent=c)
lathe("cap_ring", [(.0240, .0060), (.0248, .0064), (.0250, .0080), (.0247, .0096), (.0238, .0100), (.0240, .0060)], root, brass(), 64, parent=c)
finish(a, {"02_top": dict(direction=(-.4, -1, .4), box=((-.045, -.045, .13), (.045, .045, .25)), lens=85)}, hero=(-.45, -1, .3))
