"""A white 2000 litre roof water tank on a steel stand, with a lid and pipes. It stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("water-tank")
steel, tankm, pipe = galv(), mat("plastic_white", "#eceae4", .55), mat("pipe_grey", "#8e9296", .5)
for i, x in enumerate((-.45, .45)): box(f"beam_{i+1}", (.08, 1.5, .08), (x, 0, .46), root, steel, bevel=0)
for i, (x, y) in enumerate(((-.45, -.6), (.45, -.6), (-.45, .6), (.45, .6))): box(f"leg_{i+1}", (.06, .06, .44), (x, y, .21), root, steel, bevel=0); box(f"foot_{i+1}", (.18, .18, .02), (x, y, .01), root, steel, bevel=0)
for i in (-1, 1): box(f"cross_{'ab'[i > 0]}", (.94, .05, .05), (0, i * .6, .28), root, steel, bevel=0)
P = [(0, .50), (.62, .50), (.66, .55)]
for i in range(4): z = .64 + .29 * i; P += [(.66, z), (.685, z + .03), (.685, z + .13), (.66, z + .16)]
lathe("tank", P + [(.66, 1.80), (.60, 1.90), (.30, 2.00), (.26, 2.00), (0, 2.00)], root, tankm, 20, smooth=30)
cyl("lid", .25, .07, (0, 0, 1.995), root, dark(), 20, bev=.01)
tube("pipe_down", [Vector((.60, 0, .60)), Vector((.80, 0, .60)), Vector((.80, 0, .05)), Vector((1.15, 0, .05))], .025, root, pipe, 8)
tube("pipe_in", [Vector((-.55, 0, 1.74)), Vector((-.80, 0, 1.74)), Vector((-.80, 0, .05))], .018, root, pipe, 8)
cyl("valve", .05, .05, (.80, 0, .32), root, mat("valve_red", "#a5302a", .5), 12)

finish(a, {
    "02_closeup_stand": dict(direction=(-.6, -1, .1), box=((-.7, -.7, 0), (.9, .7, .8)), lens=60),
    "03_top": dict(direction=(.5, -1, .8), box=((-.7, -.7, 1.4), (.7, .7, 2.1)), lens=60),
}, hero=(-.6, -1, .3))
