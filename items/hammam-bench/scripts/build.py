"""A marble bench for a hammam wall, with star tiles in three pointed arches under the seat. 1.60 m long. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("hammam-bench")
st, tile = marble(), zellige(); W, D, H = 1.60, .46, .46
box("plinth", (W - .06, D - .07, .0600), (0, -(D - .07) / 2, .0300), root, red_marble(), bevel=.003)
box("body", (W - .02, D - .055, .3400), (0, -(D - .055) / 2, .2302), root, st, bevel=.004)
box("seat", (W, D, .0590), (0, -D / 2, .4300), root, st, bevel=.014, seg=4)
F = -(D - .055)
for i in range(3):
    x = (i - 1) * .51; A = arch(.43, .295)
    tiles(f"tiles_{i+1}", [(p * .93, z * .965) for p, z in A], F - .0030, F + .0050, root, tile, star=(0, .125), loc=(x, 0, .0850))
    ring(f"arch_{i+1}", A, [(p * .92, z * .955 + .004) for p, z in A], F - .0120, F + .0050, root, st, "xz", .002, loc=(x, 0, .0840))
finish(a, {"02_arch": dict(direction=(-.4, -1, .2), box=((-.3, -.46, 0), (.3, -.38, .46)), lens=70)}, hero=(-.6, -1, .5))
