"""Oval wall mirror in a dark green moulded frame. Back on y = 0, lowest point at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
W, H, BAR, D = .580, .660, .040, .030
a = args()
root = start("oval-mirror")
green = mat("paint_green", "#33463c", .36, coat=.35)
gold = mat("metal_gold", "#b08a4e", .35, metal=1)
mirror = mat("mirror", "#e6e9ea", .02, metal=1)
board = mat("board_brown", "#7d6248", .85)
steel = mat("metal_silver", "#cfcfce", .3, metal=1)
N = 96
def ring(d, y):
    # step inwards square to the edge, so the frame keeps one width all the way round
    o = []
    for i in range(N):
        t = 2 * math.pi * i / N; x, z = W / 2 * math.cos(t), H / 2 * math.sin(t); n = Vector((x / (W / 2) ** 2, 0, z / (H / 2) ** 2)).normalized()
        o.append(Vector((x, y, H / 2 + z)) - n * d)
    return o
P = [(0, 0), (0, -.012), (.0015, -.018), (.006, -.0245), (.012, -.0285), (.018, -D), (.024, -.0285), (.028, -.0245), (.0295, -.0200), (.032, -.0190), (.036, -.0175), (BAR, -.0140), (BAR, -.0050), (BAR - .010, -.0050), (BAR - .010, 0)]
loft("frame", [ring(d, y) for d, y in P], root, green, closed=True, smooth=40)
loft("gold_line", [ring(d, y) for d, y in ((.0275, -.0225), (.0295, -.0246), (.0322, -.0240), (.0340, -.0215), (.0340, -.0165), (.0275, -.0165))], root, gold, closed=True, smooth=60)
# mirror with a ground edge just inside the frame
bm = bmesh.new(); R_ = [[bm.verts.new(p) for p in ring(d, y)] for d, y in ((BAR - .0080, -.0058), (BAR - .0080, -.0082), (BAR + .0005, -.0086), (BAR + .0130, -.0104))]
for r0, r1 in zip(R_, R_[1:]):
    for i in range(N): bm.faces.new((r0[i], r0[(i + 1) % N], r1[(i + 1) % N], r1[i]))
bm.faces.new(R_[-1]); bm.faces.new(R_[0][::-1])
from_bm("mirror_glass", bm, root, mirror, smooth=4)
bm = bmesh.new(); r0, r1 = ([bm.verts.new(p) for p in ring(BAR - .0085, y)] for y in (-.0053, -.0016))
bm.faces.new(r0); bm.faces.new(r1[::-1])
for i in range(N): bm.faces.new((r0[i], r1[i], r1[(i + 1) % N], r0[(i + 1) % N]))
from_bm("back_board", bm, root, board, smooth=30)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"hanger_plate_{s}", (.012, .0012, .024), (sx * .14, -.0010, H * .80), root, steel, bevel=.0003)
    tube(f"hanger_ring_{s}", [(sx * .14 + .010 * math.sin(t), -.0014, H * .80 + .014 + .010 * math.cos(t)) for t in [2 * math.pi * i / 24 for i in range(24)]], .0008, root, steel, 8, closed=True)
finish(a, {
    "02_closeup_frame": dict(direction=(-.5, -1, .25), box=((-.30, -.03, .40), (-.06, 0, .66)), lens=70),
    "03_back": dict(direction=(.5, 1, .2), box=((-.29, -.03, 0), (.29, 0, .66)), lens=60),
}, hero=(-.5, -1, .10))
