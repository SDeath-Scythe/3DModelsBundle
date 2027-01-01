"""A bottle of sparkling wine with gold foil and a wire cage. 0.088 m wide, 0.31 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("sparkling-bottle")
g = mat("glass_green", "#2c4a2a", .05, alpha=.92, coat=.6); foil = mat("foil_gold", "#c9a251", .32, metal=1)
P = [(0, .018), (.014, .014), (.028, .004), (.034, 0), (.0405, .0012), (.0435, .006), (.0440, .014), (.0440, .135), (.0425, .158), (.0380, .181), (.0310, .202), (.0240, .219), (.0190, .234), (.0163, .249), (.0152, .262), (0, .262)]
lathe("glass", P, root, g, 64, smooth=50)
bm = bmesh.new(); R = []; n = 72                                       # the foil is a little crumpled
for k, (r, z) in enumerate(((.0287, .2110), (.0246, .2210), (.0200, .2350), (.0173, .2490), (.0163, .2620), (.0160, .2760), (.0178, .2790), (.0180, .2880), (.0164, .2920), (.0172, .2980), (.0168, .3060), (.0110, .3105))):
    R.append([bm.verts.new(((r + .0006 * math.sin(9 * t + 2.1 * k) * (.4 + .6 * (k % 2))) * math.cos(t), (r + .0006 * math.sin(9 * t + 2.1 * k) * (.4 + .6 * (k % 2))) * math.sin(t), z + (.0035 * math.sin(6 * t) if k == 0 else 0))) for t in (2 * math.pi * i / n for i in range(n))])
for A, B in zip(R, R[1:]):
    for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]))
bm.faces.new(R[-1]); bm.faces.new(R[0][::-1]); from_bm("foil", bm, root, foil, smooth=50)
st = steel()
tube("wire_ring", circle(.0190, .2835, 40), .0006, root, st, 8, closed=True)
for i in range(4): t = math.pi / 2 * i + .5; c, s = math.cos(t), math.sin(t); tube(f"wire_{i+1}", smooth_path([(.0190 * c, .0190 * s, .2835), (.0183 * c, .0183 * s, .2950), (.0178 * c, .0178 * s, .3060), (.0120 * c, .0120 * s, .3115), (.0060 * c, .0060 * s, .3120)], 4), .0006, root, st, 8)
lathe("cap_plate", [(0, .3107), (.0108, .3107), (.0112, .3115), (.0100, .3124), (0, .3130)], root, foil, 36)
band("label", .0440, .050, .118, root, paper("#f4efe2"), 195, 345); K = mat("label_ink", "#2c3a24", .7); G = mat("label_gold", "#b48a3c", .35, metal=.8)
for z, h, w, m in ((.1125, .0020, 62, G), (.0555, .0020, 62, G), (.095, .0090, 36, K), (.082, .0026, 44, K), (.076, .0022, 34, K), (.0655, .0022, 20, K)): band(f"print_{round(z*10000)}", .0445, z - h / 2, z + h / 2, root, m, 270 - w, 270 + w, t=.0004)
finish(a, {"02_top": dict(direction=(-.4, -1, .4), box=((-.03, -.03, .2), (.03, .03, .315)), lens=85)}, hero=(-.45, -1, .25))
