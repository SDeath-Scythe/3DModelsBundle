"""An iron drain grate for the gutter of a road, 0.6 x 0.3 m. Its top is on z = 0, so put it 5 mm above the road."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("drain-grate")
W, D = .60, .30
iron = mat("cast_iron", "#4a4745", .62, metal=.75)
slab("frame", [-W / 2, -W / 2 + .035, W / 2 - .035, W / 2], [-D / 2, -D / 2 + .035, D / 2 - .035, D / 2], -.0, .04, root, iron, [(1, 1)], bevel=.003, seg=1)
o = root.children[0]; o.data.transform(Matrix.Rotation(math.radians(-90), 4, "X"))
N = 11
for i in range(N): x = -W / 2 + .035 + (W - .07) * (i + .5) / N; box(f"bar_{i+1}", (.024, D - .066, .022), (x, 0, -.014), root, iron, bevel=.003, seg=1)
box("pit", (W - .04, D - .04, .004), (0, 0, -.012), root, mat("drain_dark", "#17181a", 1), bevel=0)

finish(a, {
    "02_closeup_bars": dict(direction=(-.5, -1, .8), box=((-.18, -.12, -.03), (.10, .1, 0)), lens=70),
    "03_corner": dict(direction=(-.8, -1, .5), box=((-.3, -.175, -.04), (-.12, -.04, 0)), lens=70),
}, hero=(-.6, -1, .8))
