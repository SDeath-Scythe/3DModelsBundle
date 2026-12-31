"""Clear stand with four stacks of leaflets about trips, two in front and two behind. The covers are our own pictures. Front -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from artframes import picture

a = args(); root = start("leaflet-stand")
clear = mat("acrylic", "#dfe9ea", .06, alpha=.17); edge = mat("acrylic_edge", "#bfd4d4", .15); paper = mat("paper_white", "#efece4", .75); cover = mat("print_leaflets", "#ffffff", .5, tex="print_leaflets.jpg")
W, LEAN = .236, 14
root_ = empty("lean", root); 
def stack(k, x, y, z, n):
    """A stack of leaflets that leans back. k = which of the four covers."""
    e = empty(f"leaflets_{k + 1}", root, (x, y, z)); e.rotation_euler.x = -math.radians(LEAN)
    t = .0011 * n; box(f"paper_{k + 1}", (.099, t, .208), (0, t / 2, .104), root, paper, bevel=.0003, parent=e)
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); v = [bm.verts.new(p) for p in ((-.0495, -.0003, 0), (.0495, -.0003, 0), (.0495, -.0003, .208), (-.0495, -.0003, .208))]; f = bm.faces.new(v)
    for l, (u, w) in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = ((k + u) / 4, w)
    from_bm(f"cover_{k + 1}", bm, root, cover, keep_uv=True, parent=e)
for j, (y, z) in enumerate(((-.022, .012), (.040, .082))):
    for i, x in enumerate((-.056, .056)): stack(2 * j + i, x, y, z, 12 - 3 * i - j)
def pane(n, w, h, x, y, z, rx):
    o = box(n, (w, .003, h), (x, y, z), root, clear, bevel=.0006); o.rotation_euler.x = -math.radians(rx); return o
c, s = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
for j, (y, z) in enumerate(((-.022, .012), (.040, .082))):
    pane(f"back_{j + 1}", W, .200, 0, y + .0185 + .1 * s, z + .1 * c - .002, LEAN); pane(f"front_{j + 1}", W, .062, 0, y - .0070 + .031 * s, z + .031 * c - .002, LEAN)
    box(f"shelf_{j + 1}", (W, .030, .003), (0, y + .0055, z - .0022), root, edge, bevel=.0006)
for sx, n in ((-1, "left"), (1, "right")):
    prism(f"side_{n}", [(-.036, 0), (.106, 0), (.106, .012), (.112, .230), (.100, .230), (.052, .082), (.022, .082), (-.020, .070), (-.036, .012)], sx * (W / 2 + .0002), sx * (W / 2 + .0036), root, clear, plane="yz", bevel=.0005)
box("foot", (W, .142, .003), (0, .035, .0016), root, edge, bevel=.0006)
outward("cover_1", "cover_2", "cover_3", "cover_4")
finish(a, {"02_the_covers": dict(direction=(-.25, -1, .35), box=((-.12, -.03, .02), (.12, .05, .26)), lens=65)}, hero=(-.45, -1, .35))
