"""A range of dry rocky hills, 120 m long, 40 m deep and about 22 m high, for the far edge of a scene. Its front foot is on y = 0. The ends run out to nothing, so several can lap over each other."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("hill-range")
from mathutils import noise
import numpy as np
W, D, nx, ny = 120.0, 40.0, 110, 26
def height(u, v):                                  # u along 0..1, v from the front foot to the back 0..1
    x, y = u * W, v * D
    bx, by = (noise.noise(Vector((x * .035, y * .035, k))) * 11 + noise.noise(Vector((x * .11, y * .11, k + 3))) * 3 for k in (7, 19))
    q = Vector(((x + bx) * .030 + 3.1, (y + by) * .045 + 1.7, .4)); n, a, f = 0, .55, 1.0
    for i in range(5): n += a * (1 - abs(noise.noise(q * f + Vector((i * 7.3, 0, 0)))) * 2.1); a *= .48; f *= 2.05      # sharp ridges with gullies between them
    peaks = sum(q_ * math.exp(-((u - p) / s) ** 2) for p, q_, s in ((.20, .42, .10), (.36, .62, .11), (.52, .34, .09), (.66, .58, .11), (.82, .32, .09)))
    ends = min(1, u / .14, (1 - u) / .14); ends = ends * ends * (3 - 2 * ends); up = math.sin(math.pi * min(1, v ** .75)) if v < 1 else 0
    return max(0, 30 * ends * up ** .85 * (.12 + .88 * peaks) * (.40 + .60 * 1.25 * math.tanh(max(0, n) ** 1.1)))
bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
G = [[bm.verts.new((W * (i / nx - .5), D * j / ny + (2.2 * noise.noise(Vector((i * .21, 0, 5))) if j == 0 else 0), height(i / nx, j / ny) - .4)) for i in range(nx + 1)] for j in range(ny + 1)]
for j in range(ny):
    for i in range(nx):
        q = [G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]]
        for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (i + j) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3])): bm.faces.new(t)
for f in bm.faces:
    for l in f.loops: c = l.vert.co; l[uv].uv = (c.x / 30, (c.y * .55 + c.z) / 30)
me = bpy.data.meshes.new("hills"); bm.to_mesh(me); bm.free(); me.materials.append(mat("rock_hill", "#ffffff", 1, tex="rock_hill.jpg"))
o = link(bpy.data.objects.new("hills", me), root); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(24))

finish(a, {
    "02_closeup_ridge": dict(direction=(-.4, -1, .15), box=((-25, 0, 0), (15, 20, 22)), lens=50),
    "03_from_above": dict(direction=(.5, -1, .9), lens=50),
}, hero=(-.25, -1, .16))
