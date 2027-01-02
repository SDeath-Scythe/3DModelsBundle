"""Large raised letters for the top of a building front. They read RESTAURANT and stand a little away from the wall on short pins."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("front-letters")
m = mat("letter_maroon", "#6e3a31", .45, coat=.15)
solid("letters", "RESTAURANT", 1.60, .070, root, m, loc=(0, -.025, 0))
lo = min(v.co.x for v in bpy.data.objects["letters"].data.vertices); n = 0
from mathutils.bvhtree import BVHTree
t = BVHTree.FromObject(bpy.data.objects["letters"], bpy.context.evaluated_depsgraph_get())
for i in range(40):                                                        # a pin wherever there is a letter in front of it, high and low
    for z in (-.24, .24):
        x = lo + .09 + (-2 * lo - .18) * i / 39
        if all(t.ray_cast(Vector((x + dx, .5, z + dz)), Vector((0, -1, 0)))[0] for dx in (-.02, .02) for dz in (-.02, .02)):
            n += 1; rod(f"pin_{n:02d}", .009, .0254, (x, -.0127, z), root, steel(), 12, axis="y")
finish(a, {"02_closeup_letter": dict(direction=(-.8, -1, .3), box=((lo, -.1, -.35), (lo + 1.1, 0, .35)), lens=65),
           "03_closeup_side": dict(direction=(-1, -.5, .1), box=((lo, -.1, -.35), (lo + .5, 0, .35)), lens=65)}, hero=(-.45, -1, .1), lift=.6)
