"""A long low planter for the edge of the terrace, 2.4 m long: a pale stone wall with a capping, white pebbles and a row of tall grasses."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("grass-trough")
L, D, H, T = 2.40, .50, .65, .07; rnd = random.Random(7)
slab("wall", [-L / 2, -L / 2 + T, L / 2 - T, L / 2], [-D / 2, -D / 2 + T, D / 2 - T, D / 2], 0, H - .0302, root, stone(), [(1, 1)], bevel=0, uv=1.2).rotation_euler = (math.pi / 2, 0, 0)
o = bpy.data.objects["wall"]; o.data.transform(Matrix.Rotation(math.pi / 2, 4, "X")); o.rotation_euler = (0, 0, 0)
if min(v.co.z for v in o.data.vertices) < -.01: o.data.transform(Matrix.Translation((0, 0, H - .0302)))
c = slab("capping", [-L / 2, -L / 2 + T + .012, L / 2 - T - .012, L / 2], [-D / 2 - .012, -D / 2 + T + .012, D / 2 - T - .012, D / 2 + .012], 0, .030, root, stone(), [(1, 1)], bevel=.003)
c.data.transform(Matrix.Translation((0, 0, H - .030)) @ Matrix.Rotation(math.pi / 2, 4, "X"))
for i in range(1, 3): box(f"stone_joint_{i}", (.004, .003, H - .0310), (-L / 2 + i * .8, -D / 2 - .0005, (H - .0310) / 2), root, grout(), bevel=0)
box("soil", (L - 2 * T - .0004, D - 2 * T - .0004, .04), (0, 0, H - .110), root, mat("soil", "#4a3b2e", .95), bevel=0)
pebbles("pebbles", -L / 2 + T + .03, L / 2 - T - .03, -D / 2 + T + .03, D / 2 - T - .03, H - .082, .026, 400, root, mat("pebble_white", "#efece5", .7), 3, sub=2)
bm = bmesh.new()
for i in range(9):
    for s in (-1, 1): blades(bm, (-L / 2 + .17 + i * .2575 + s * .03, s * .075 + rnd.uniform(-.01, .01), H - .095), 105, .74, .30, .0075, rnd, spread=.05)
from_bm("grass", bm, root, leaf("#84883f"), smooth=80); bm = bmesh.new()
for i in range(9): blades(bm, (-L / 2 + .17 + i * .2575, rnd.uniform(-.06, .06), H - .095), 46, .84, .34, .0065, rnd, spread=.07)
from_bm("grass_dry", bm, root, mat("straw_gold", "#c2a765", .7, double=True), smooth=80)
finish(a, {"02_closeup_grass": dict(direction=(-.6, -1, .5), box=((-1.2, -.25, .55), (-.5, .25, 1.05)), lens=65),
           "03_closeup_pebbles": dict(direction=(-.3, -1, 1.0), box=((-.35, -.25, .55), (.1, .1, .70)), lens=70)}, hero=(-.6, -1, .42))
