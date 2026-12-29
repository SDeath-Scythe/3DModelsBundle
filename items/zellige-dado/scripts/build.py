"""Lower part of a wall in star tiles with a carved band on top, 1.20 m high and 1.80 m wide."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("zellige-dado")
D = .040; stone = mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3); g = glaze("glaze_blue", "#1f3f80"); w = glaze("glaze_white", "#ece5d6"); gr = glaze("glaze_green", "#227058")
box("backing", (BAY - .002, .0295, 1.192), (0, -.01675, .598), root, plaster(), bevel=0)
box("skirting", (BAY, D, .10), (0, -D / 2, .05), root, stone, bevel=.003, uv=.8)
panel("star_tiles", -.9, .9, .100, 1.00, -D + .008, root, wall_tiles(), .30)
box("border_green", (BAY, D - .004, .022), (0, -(D - .004) / 2, 1.011), root, gr, bevel=.004)
# the border: small pointed merlons in blue and white that lock into each other
bm = bmesh.new(); s = .10; y = -D + .006
bm_box(bm, (BAY, .001, .118), (0, y + .0005, 1.081), mi=1)
for i in range(18):
    x = -.9 + s * (i + .5); P = [(-.044, 0), (.044, 0), (.044, .020), (.028, .020), (.028, .046), (.012, .046), (.012, .078), (0, .100), (-.012, .078), (-.012, .046), (-.028, .046), (-.028, .020), (-.044, .020)]
    bm_prism(bm, [(x + u, 1.024 + v) for u, v in P], y - .003, y, mi=0)
from_bm("border_steps", bm, root, [g, w], smooth=20, uv=.4)
box("edge", (BAY, D, .024), (0, -D / 2, 1.152), root, gr, bevel=.004)
box("top", (BAY, D + .012, .036), (0, -(D + .012) / 2, 1.182), root, stone, bevel=.008, uv=.8)
finish(a, {"02_border": dict(direction=(-.4, -1, .3), box=((-.35, -.06, .85), (.25, 0, 1.2)), lens=70), "03_stars": dict(direction=(.2, -1, .1), box=((-.3, -.06, .3), (.3, 0, .8)), lens=70)}, hero=(-.45, -1, .2))
