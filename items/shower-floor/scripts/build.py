"""The floor of a shower you can roll into: small rough tiles that lie level with the room, 1.20 x 1.20 m, with a steel grate along the back. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("shower-floor")
t, g, m, dark = mat("tile_rough", "#aeb4b2", .75), mat("grout_grey", "#8b908e", .9), steel(), mat("hole_dark", "#101112", .8)
S, N = 1.20, 24; box("bed", (S, S - .09, .0030), (0, -S / 2 - .045, .0015), root, g, bevel=0); bm = bmesh.new(); q = S / N
for i in range(N):
    for j in range(N - 2): bm_box(bm, (q - .0035, q - .0035, .0035), (-S / 2 + q * (i + .5), -S + q * (j + .5), .0035), 0)
from_bm("tiles", bm, root, t, smooth=30); box("channel", (S, .090, .0010), (0, -.0450, .0006), root, dark, bevel=0)
for i, y in enumerate((-.006, -.084), 1): box(f"grate_edge_{i}", (S, .010, .0052), (0, y, .0026), root, m, .0008)
bm = bmesh.new()
for i in range(60): bm_box(bm, (.0110, .070, .0042), (-S / 2 + .02 * (i + .5), -.045, .0026), 0)
from_bm("grate", bm, root, m, smooth=30)
finish(a, {"02_grate": dict(direction=(-.5, -1, 1), box=((-.6, -.3, 0), (-.2, 0, .01)), lens=65)}, hero=(-.6, -1, .9))
