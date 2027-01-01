"""A heated stone lounger for the spa: one long curve covered in small glass mosaic, with a neck pillow. 1.85 m long."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("warm-lounger")
m = mosaic(); W = .66
K = [(-.92, .300), (-.80, .335), (-.60, .400), (-.38, .440), (-.18, .385), (.02, .330), (.16, .330), (.34, .405), (.54, .560), (.74, .720), (.88, .800), (.925, .812)]
T = [(p[1], p[2]) for p in smooth_path([(0, *k) for k in K], 4)]
poly = T + [(.950, .790), (.915, .720), (.80, .560), (.66, .360), (.60, .200), (.58, 0), (-.70, 0), (-.74, .140), (-.84, .235), (-.930, .262)]
prism("body", poly, -W / 2, W / 2, root, m, plane="yz", bevel=.003, seg=1, uv=.40, smooth=40)
cushion("neck_pillow", .40, .17, .075, root, mat("towel_sand", "#d9c6a8", .95, normal="linen_n.jpg", nstr=.5), (0, .735, .758), rot=(math.radians(39), 0, 0))
finish(a, {"02_side": dict(direction=(-1, 0, .05), box=((-.33, -.95, 0), (.33, .95, .85)), lens=70)}, hero=(-1, -.8, .45))
