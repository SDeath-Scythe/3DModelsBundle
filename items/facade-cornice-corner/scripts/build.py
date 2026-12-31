"""The outer corner of `facade-cornice`: the cornice turns 90 degrees round the corner of a building. The corner of the walls is at x = 0, y = 0; one arm runs 0.30 m to -X, the other 0.30 m to +Y. The foot is on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-cornice-corner")
mitre("board", [(.01, .010), (-.035, .010), (-.035, .350), (.01, .350)], .30, .30, root, taupe())
mitre("foot", [(.01, -.07), (-.07, -.07), (-.09, -.04), (-.09, .01), (.01, .01)], .30, .30, root, white())
mitre("top", [(.01, .35), (-.42, .35), (-.42, .358), (-.44, .358), (-.44, .35), (-.46, .37), (-.46, .44), (-.52, .50), (-.52, .56), (.01, .60)], .30, .30, root, white())
S = [(-.03, .05), (-.075, .055), (-.10, .085), (-.115, .13), (-.14, .18), (-.19, .22), (-.27, .245), (-.34, .265), (-.375, .30), (-.38, .353), (-.03, .353)]
prism("bracket_1", S, -.155, -.045, root, white(), plane="yz", uv=1.2)
prism("bracket_2", [(-y, z) for y, z in S], .045, .155, root, white(), plane="xz", uv=1.2)

finish(a, {
    "02_closeup_corner": dict(direction=(.9, -1, -.3), box=((-.2, -.5, -.05), (.5, .2, .6)), lens=65),
    "03_from_above": dict(direction=(.8, -1, .8), lens=60),
}, hero=(.7, -1, -.25), lift=4)
