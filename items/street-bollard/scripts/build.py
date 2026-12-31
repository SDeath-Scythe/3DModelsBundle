"""A 0.9 m steel bollard with a rounded top and two light bands, to keep cars off a pavement."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("street-bollard")
lathe("post", [(0, 0), (.060, 0), (.060, .800), (.056, .835), (.044, .866), (.024, .886), (0, .892)], root, charcoal(), 40, smooth=40)
lathe("foot_ring", [(.0595, 0), (.095, 0), (.095, .010), (.086, .020), (.066, .024), (.0595, .034)], root, charcoal(), 40)
for i, z in enumerate((.600, .705)): lathe(f"band_{i+1}", [(.0595, z), (.0622, z), (.0622, z + .055), (.0595, z + .055)], root, mat("band_light", "#f2efe6", .35), 40)
lathe("neck_ring", [(.0595, .792), (.0655, .795), (.0655, .807), (.0595, .810)], root, mat("metal_bronze", "#7d5b38", .4, metal=.9), 40)

finish(a, {
    "02_closeup_top": dict(direction=(-.5, -1, .4), box=((-.07, -.07, .56), (.07, .07, .9)), lens=70),
    "03_foot": dict(direction=(-.5, -1, .5), box=((-.1, -.1, 0), (.1, .1, .15)), lens=70),
}, hero=(-.6, -1, .3))
