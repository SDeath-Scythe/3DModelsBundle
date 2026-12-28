"""Bathroom wall section with white wave-relief tiles. The tile face is on y = 0 and the wall is behind it, same grid as the plain wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 1.20, 2.70, .12
TW, TH, TT = .60, .30, .009            # tile size and thickness
J = .002                               # joint
AMP, PITCH = .0024, .050               # height and spacing of the waves

a = args()
root = start("wall-tiled")
tile = mat("tile_wave", "#f4f4f1", .12, coat=.4)
grout = mat("grout_white", "#dcd9d2", .9)
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)

def wave_tile(seed):
    """One tile: real wave relief on the face, flat back and square edges."""
    w, h, nx, nz = TW - J, TH - J, 26, 48
    bm = bmesh.new(); g = []
    for i in range(nx + 1):
        col = []
        for k in range(nz + 1):
            x, z = -w / 2 + w * i / nx, h * k / nz
            ph = 2 * math.pi * z / PITCH + 1.5 * math.sin(2 * math.pi * x / TW + seed) + .6 * math.sin(4 * math.pi * x / TW + 2.1 * seed)
            edge = min(1, min(i, nx - i) / 1.0 + .0, min(k, nz - k) / 2.0)
            col.append(bm.verts.new((x, AMP * (1 - (math.sin(ph) + 1) / 2 * edge) - .0 , z)))
        g.append(col)
    for i in range(nx):
        for k in range(nz): bm.faces.new((g[i][k], g[i + 1][k], g[i + 1][k + 1], g[i][k + 1]))
    rim = [g[i][0] for i in range(nx + 1)] + [g[nx][k] for k in range(1, nz + 1)] + [g[i][nz] for i in range(nx - 1, -1, -1)] + [g[0][k] for k in range(nz - 1, 0, -1)]
    back = [bm.verts.new((v.co.x, TT, v.co.z)) for v in rim]
    n = len(rim)
    for i in range(n): bm.faces.new((rim[i], back[i], back[(i + 1) % n], rim[(i + 1) % n]))
    bm.faces.new(back)
    return bm

kinds = []
for c in range(int(W / TW)):
    for r in range(round(H / TH)):
        k = (c + 2 * r) % 3
        x, z = -W / 2 + TW * (c + .5), TH * r + J / 2
        n = f"tile_{c+1}_{r+1}"
        if k >= len(kinds):
            for q in range(len(kinds), k + 1): kinds.append(None)
        if kinds[k] is None:
            kinds[k] = from_bm(n, wave_tile(1.7 * k), root, tile, loc=(x, 0, z), smooth=40)
        else:                                             # same tile again: shares its mesh, so the file stays small
            o = bpy.data.objects.new(n, kinds[k].data); kinds[k].users_collection[0].objects.link(o)
            o.parent = root; o.location = (x, 0, z)
box("grout_bed", (W, .0064, H), (0, .0062, H / 2), root, grout, bevel=0)
slab("wall", (-W / 2, W / 2), (0, H), .0095, T, root, wall, bevel=0, uv=.40, grain="z")

finish(a, {
    "02_closeup_waves": dict(direction=(-.9, -1, .5), box=((-.35, -.002, 1.0), (.25, .01, 1.4)), lens=70),
    "03_edge": dict(direction=(-1, -.8, .3), box=((-.62, 0, 2.45), (-.4, .12, 2.70)), lens=75),
}, hero=(-.6, -1, .22))
