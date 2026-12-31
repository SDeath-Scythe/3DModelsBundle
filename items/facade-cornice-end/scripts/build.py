"""A closed end for `facade-cornice`: the cornice turns back into its own wall. The arm runs 0.30 m to -X and the end stands 0.52 m past x = 0. The back is on y = 0 and the foot on z = 0. Mirror it for the other end."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-cornice-end")
mitre("board", [(.01, .010), (-.035, .010), (-.035, .350), (.01, .350)], .30, None, root, taupe())
mitre("foot", [(.01, -.07), (-.07, -.07), (-.09, -.04), (-.09, .01), (.01, .01)], .30, None, root, white())
mitre("top", [(.01, .35), (-.42, .35), (-.42, .358), (-.44, .358), (-.44, .35), (-.46, .37), (-.46, .44), (-.52, .50), (-.52, .56), (.01, .60)], .30, None, root, white())
S = [(-.03, .05), (-.075, .055), (-.10, .085), (-.115, .13), (-.14, .18), (-.19, .22), (-.27, .245), (-.34, .265), (-.375, .30), (-.38, .353), (-.03, .353)]
prism("bracket_1", S, -.155, -.045, root, white(), plane="yz", uv=1.2)

finish(a, {
    "02_closeup_end": dict(direction=(1, -.7, -.3), box=((-.1, -.5, -.05), (.5, .0, .6)), lens=65),
    "03_from_above": dict(direction=(.8, -1, .8), lens=60),
}, hero=(.7, -1, -.25), lift=4)
