"""A soft round tunnel to crawl through, in five colored rings. 1.5 m long, 0.66 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("play-tunnel")
L, R_, T = 1.50, .30, .050; ks = ("coral", "cream", "sky", "cream", "sage"); n = 5; w = L / n
for i in range(n):
    x0 = -L / 2 + w * i + .002; x1 = x0 + w - .004; b = .016
    lathe(f"ring_{i+1}", [(R_, x0 + b), (R_ + b * .3, x0 + b * .3), (R_ + b, x0), (R_ + T - b, x0), (R_ + T - b * .3, x0 + b * .3), (R_ + T, x0 + b), (R_ + T + .006, (x0 + x1) / 2), (R_ + T, x1 - b), (R_ + T - b * .3, x1 - b * .3), (R_ + T - b, x1), (R_ + b, x1), (R_ + b * .3, x1 - b * .3), (R_, x1 - b), (R_, x0 + b)], root, foam(ks[i]), 72, axis="x", loc=(0, 0, R_ + T + .0062), smooth=60)
def foot(s): return [(-.28, 0), (.28, 0)] + [((R_ + T + .0068) * math.sin(t), R_ + T + .0062 - (R_ + T + .0068) * math.cos(t)) for t in (math.radians(46 - 92 * i / 24) for i in range(25))]
for s in (-1, 1): prism(f"foot_{'left' if s < 0 else 'right'}", foot(s), s * .45 - .11, s * .45 + .11, root, foam("mustard"), plane="yz", bevel=.0) 
finish(a, {"02_inside": dict(direction=(-1, -.35, .15), box=((-.76, -.35, 0), (-.4, .35, .7)), lens=55)}, hero=(-.9, -1, .5))
