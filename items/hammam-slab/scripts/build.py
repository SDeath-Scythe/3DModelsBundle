"""The warm stone in the middle of a hammam: eight sides with star tiles, marble corner posts and a marble top with a star in it. 2.00 m across."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("hammam-slab")
st, red, br, dk = marble(), red_marble(), brass(), dark()
H, R = .46, 1.02
prism("plinth", ngon(R - .15), 0, .0600, root, red, plane="xy", bevel=.004)
prism("core", ngon(R - .125), .0602, .3980, root, dk, plane="xy")
side = 2 * (R - .10) * math.sin(math.pi / 8)
for k in range(8):
    t = k * math.pi / 4; ap = (R - .10) * math.cos(math.pi / 8)
    face(f"tiles_{k+1}", side - .07, .300, .016, ((ap - .012) * math.cos(t), (ap - .012) * math.sin(t), .0800), t + math.pi / 2, root, zellige(), .300, 2)
    for i, (z, h) in enumerate(((.0605, .0190), (.3805, .0180))):                         # marble bands under and over the tiles
        o = box(f"band_{k+1}_{'foot' if i == 0 else 'head'}", (side - .05, .030, h), ((ap - .012) * math.cos(t), (ap - .012) * math.sin(t), z + h / 2), root, st, bevel=.003); o.rotation_euler.z = t + math.pi / 2
    c = math.pi / 8 + t
    cyl(f"post_{k+1}", .040, .3380, ((R - .115) * math.cos(c), (R - .115) * math.sin(c), .0602), root, st, 24, bev=.006)
prism("top", ngon(R), .3985, H, root, st, plane="xy", bevel=.016, seg=4, uv=1.4)
Z = H + .0002
ring("line_outer", ngon(.86), ngon(.845), Z, Z + .0012, root, br); ring("line_inner", ngon(.80), ngon(.787), Z, Z + .0012, root, br)
ring("border", ngon(.844), ngon(.801), Z, Z + .0008, root, red)
prism("star", star(.50), Z, Z + .0010, root, red, plane="xy"); ring("star_edge", star(.512), star(.5005), Z, Z + .0014, root, br)
prism("star_middle", star(.27, turn=math.pi / 8), Z + .0011, Z + .0020, root, mat("marble_cream", "#ffffff", .24, tex="marble_cream.jpg", coat=.3), plane="xy")
finish(a, {"02_star": dict(direction=(-.3, -.8, 1.1), box=((-.6, -.6, .4), (.6, .6, .47)), lens=60),
           "03_tiles": dict(direction=(-.4, -1, .15), box=((-.5, -1.02, 0), (.5, -.8, .46)), lens=70)}, hero=(-.5, -1, .62))
