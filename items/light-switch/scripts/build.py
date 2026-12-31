"""Double light switch with a brushed brass plate and two rockers. The left rocker is pressed. The back is on y = 0, the middle on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("light-switch")
brass = mat("metal_brass_brushed", "#c4a36a", .34, metal=1); white = mat("switch_white", "#f2f0ea", .35); gap = mat("plastic_black", "#1f1f21", .5)
prism("plate", rounded_rect(.086, .086, .007, 6), -.0085, 0, root, brass, bevel=.0016, seg=3); prism("recess", rounded_rect(.0530, .0530, .002, 4), -.0089, -.0084, root, gap, bevel=.0002)
for s, n in ((-1, "left"), (1, "right")):
    e = empty(f"rocker_{n}", root, (s * .0130, -.0090, 0)); P = [(-.0252, .0000), (-.0252, -.0014), (0, -.0036), (.0252, -.0058), (.0252, .0000)]
    if s > 0: P = [(-z, y) for z, y in P][::-1]
    prism(f"rocker_{n}_key", [(y, z) for z, y in P], -.0124, .0124, root, white, plane="yz", bevel=.0005, parent=e)
finish(a, {"02_rockers": dict(direction=(-.7, -1, .3), box=((-.04, -.02, -.04), (.04, 0, .04)), lens=80)}, hero=(-.5, -1, .25))
