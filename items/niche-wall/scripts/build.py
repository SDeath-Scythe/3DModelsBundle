"""A thick wall section, 2.4 m wide, in rough sand-colored plaster, with a tall arched niche set into it. A warm line of light runs round the back of the niche."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("niche-wall")
from facade import wall, cut
W, D, A, S0, S = 2.40, .34, .58, .48, 2.02
rough = mat("plaster_rough", "#ffe3bd", .95, tex="limewash.jpg", normal="paint_n.jpg", nstr=.42)
ob = wall("wall", W, WALL_H, root, rough, y0=0, y1=D, uv=2.4)
cut(ob, [arch_pts(A, S0, S)], -.05, .26)
lit = mat("plaster_lit", "#ffffff", .95, tex="niche_glow.jpg", normal="paint_n.jpg", nstr=.5, emit="#ffffff", estr=.42); nt = lit.node_tree; b = nt.nodes["Principled BSDF"]
nt.links.new(b.inputs["Base Color"].links[0].from_socket, b.inputs["Emission Color"])       # the light falls off from the edge of the back to its middle
back = prism("niche_back", arch_pts(A - .0005, S0 + .0005, S), .2560, .2595, root, lit, plane="xz", uv=1.2); u = back.data.uv_layers[0].data
for l in back.data.loops: c = back.data.vertices[l.vertex_index].co; u[l.index].uv = (c.x / (2 * A) + .5, (c.z - S0) / (S - S0 + A))
arch_band("light_line", A - .014, A - .002, S0 + .016, S, .2395, .2540, root, glow())
box("light_line_foot", (2 * A - .030, .0145, .012), (0, .24675, S0 + .0085), root, glow(), bevel=0)
box("ledge", (2 * A - .002, .2340, .022), (0, .1200, S0 + .0115), root, stone(), bevel=.003)
finish(a, {"02_closeup_niche": dict(direction=(-.5, -1, .05), box=((-.62, 0, 1.6), (.3, .26, 2.65)), lens=60),
           "03_closeup_ledge": dict(direction=(-.5, -1, .55), box=((-.62, 0, .40), (.1, .26, .90)), lens=65)}, hero=(-.45, -1, .08))
