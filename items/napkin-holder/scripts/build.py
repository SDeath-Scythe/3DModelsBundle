"""A small white holder with two curved sides and a stack of white paper napkins folded to triangles between them."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("napkin-holder")
c = mat("ceramic_white", "#f6f5f1", .25, coat=.4); pw = mat("paper_white", "#fbfaf5", .85); rnd = random.Random(3)
top("foot", rounded_rect(.130, .052, .010, 5), 0, .0068, root, c, bevel=.0015)
side = [(-.0600, 0), (.0600, 0)] + [(.0615 * math.cos(t), .004 + .060 * math.sin(t)) for t in [math.pi * k / 48 for k in range(49)]]
for n, y in (("front", -.0235), ("back", .0235)): prism(f"side_{n}", side, y - .0022, y + .0022, root, c, plane="xz", bevel=.0012, loc=(0, 0, .0070), smooth=50)
for i in range(13):
    y = -.0186 + i * .0031; s = rnd.uniform(-.0015, .0015); bm = bmesh.new()
    bm_prism(bm, [(-.068 + s, .0002), (.068 + s, .0002), (.002 + s, .0720 + rnd.uniform(-.001, .001)), (-.002 + s, .0720)], y - .00115, y + .00115, plane="xz")
    for e_ in bm.verts: e_.co.y += math.sin(e_.co.z * 30) * .0006 * (1 if i % 2 else -1) * (e_.co.z > .01)
    from_bm(f"napkin_{i+1:02d}", bm, root, pw, loc=(0, 0, .0070), smooth=30)
finish(a, {"02_closeup_folds": dict(direction=(-1, -.55, .5), box=((-.07, -.03, .03), (.0, .03, .08)), lens=75),
           "03_closeup_side": dict(direction=(-.3, -1, .25), lens=70)}, hero=(-.7, -1, .45))
