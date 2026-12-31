"""The wall over an entrance, 6.4 m wide and one floor high: white boards with an empty grey sign panel in front. The wall line is y = 0 and the boards stand out from it. Put any name on the panel."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-sign-band")
W, Y = 6.40, -.62                                 # Y = the front of the boards
N = 10; P = FL / N
wall("wall", W, FL, root, taupe(), y0=Y + .0905)
for i in range(N): box(f"board_{i+1}", (W + .086, .09, P - .045), (0, Y + .0455, P * (i + .5)), root, white(), bevel=.005)
for i in range(N):
    for s in (-1, 1): box(f"side_board_{i+1}_{(s+3)//2}", (.050, -Y - .10, P - .045), (s * (W / 2 + .018), (Y + .095) / 2, P * (i + .5)), root, white(), bevel=0)
SW, SH, SZ = 4.60, 1.70, .95
box("sign_panel", (SW, .09, SH), (0, Y - .085, SZ + SH / 2), root, mat("sign_dark", "#2b231e", .38), bevel=.004)
frame("sign_edge", -SW / 2 - .03, SW / 2 + .03, SZ - .03, SZ + SH + .03, .034, Y - .145, Y - .035, root, silver(), bevel=.003)
from lettering import letters
g = mat("letters_gold", "#d9a441", .28, metal=.9)
t = letters("letters", "HOTEL", .92, root, g, (0, Y - .131, SZ + SH / 2), spacing=1.25, res=12)       # change the word here
q = t.modifiers.new("thick", "SOLIDIFY"); q.thickness, q.offset = .05, 1; apply_mods(t)
for i, x in enumerate((-1.6, 0, 1.6)):
    for k, z in enumerate((SZ + .3, SZ + SH - .3)): cyl(f"sign_fixing_{i+1}_{k+1}", .03, .085, (x, Y - .055, z), root, silver(), 16, axis="y")

finish(a, {
    "02_closeup_sign_corner": dict(direction=(-.7, -1, .3), box=((-2.6, -.8, 2.0), (-1.4, -.5, 2.9)), lens=65),
    "03_from_below": dict(direction=(.4, -1, -.5), lens=60),
}, hero=(-.5, -1, .15), lift=2.0)
