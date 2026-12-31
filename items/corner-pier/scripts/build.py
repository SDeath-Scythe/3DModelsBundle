"""Corner of the arcade, 3.96 m tall: a square pier with an arm under the end of each arch, star tiles below and carved plaster above."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("corner-pier")
ws = plaster(); C, A_ = THICK / 2, THICK / 2 + FOOT                         # the pier stands on 0, 0; its arms run to -x and -y, towards the courtyard
def ell(g=0): return [(C + g, C + g), (-A_ - g, C + g), (-A_ - g, -C - g), (-C - g, -C - g), (-C - g, -A_ - g), (C + g, -A_ - g)]
def band(name, z0, z1, g, m, uv=.4, bevel=.003):
    return prism(name, ell(g), z0, z1, root, m, plane="xy", bevel=bevel, uv=uv, smooth=30)
band("plinth", 0, .10, .014, mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3), .8)
core = band("core", .10, 2.02, -.004, ws); band("plain_wall", 1.201, 1.689, -.003, ws, bevel=0)      # the bare part has corners of its own, so the shade in its corners is right
def faces(name, z0, z1, g, m, uv):
    """pictures on every side of the L, lined up on the corners"""
    P = ell(g); bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); s = 0
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
        L = math.dist((x0, y0), (x1, y1)); f = bm.faces.new([bm.verts.new(p) for p in ((x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1))])
        for l, u in zip(f.loops, ((0, 0), (L, 0), (L, z1 - z0), (0, z1 - z0))): l[lay].uv = ((u[0] - L / 2) / uv, u[1] / uv)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); return link(bpy.data.objects.new(name, me), root)
faces("star_tiles", .10, 1.00, 0, wall_tiles(), .30); blue = glaze("glaze_blue", "#1f3f80")
band("green_line", 1.00, 1.022, .004, glaze("glaze_green", "#227058")); band("white_tiles", 1.022, 1.14, 0, glaze("glaze_white", "#ece5d6"), bevel=0)
for i, (x, y, sx, sy) in enumerate(((C, C, -1, -1), (-A_, C, 1, -1), (-A_, -C, 1, 1), (-C, -A_, 1, 1), (C, -A_, -1, 1))): box(f"corner_strip_{i+1}", (.017, .017, .90), (x + sx * .0055, y + sy * .0055, .55), root, blue, bevel=.003)
band("tile_edge", 1.14, 1.20, .006, glaze("glaze_blue", "#1f3f80"), bevel=.012)
faces("carved_band", 1.72, 2.02, .001, carved(), .30); band("band_line", 1.69, 1.72, .008, ws)
band("ledge_low", 2.02, 2.05, .006, ws, bevel=.004); band("ledge", 2.05, 2.10, .008, ws, bevel=.006)
box("post", (THICK - .001, THICK - .001, 1.86), (0, 0, 3.03), root, ws, bevel=0, uv=.4)
finish(a, {
    "02_tiles": dict(direction=(-.7, -1, .15), box=((-.42, -.42, 0), (.16, .16, 1.25)), lens=70),
    "03_ledge": dict(direction=(-.7, -1, .25), box=((-.42, -.42, 1.6), (.16, .16, 2.3)), lens=70),
}, hero=(-.75, -1, .2))
