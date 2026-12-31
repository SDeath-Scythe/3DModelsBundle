"""Steel wall rail with hooks for a kitchen: two ladles, a skimmer, a spatula, a whisk and tongs. The back is on y = 0; the rail is at the top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("utensil-rail")
steel = mat("metal_steel", "#d5d7d8", .16, metal=1); black = mat("plastic_black", "#1f1f21", .5)
W, Z, Y = .900, .420, -.045
rod("rail", .0085, W, (0, Y, Z), root, steel, 20, bev=.002, axis="x")
for i, x in enumerate((-.360, .360)): lathe(f"bracket_{i + 1}_plate", [(0, 0), (.022, 0), (.021, -.004), (.008, -.006), (.007, Y), (0, Y)], root, steel, 28, loc=(x, 0, Z), axis="y", smooth=35)
X = [-.290, -.170, -.050, .060, .170, .280]
def hook(i, x): tube(f"hook_{i}", smooth_path([(x, Y + .010, Z + .004), (x, Y + .003, Z + .0118), (x, Y - .009, Z + .008), (x, Y - .0112, Z - .010), (x, Y - .0112, Z - .030), (x, Y - .018, Z - .038), (x, Y - .026, Z - .030)], 5), .0019, root, steel, 8)
def shaft(n, x, L, y=Y - .019): prism(n + "_shaft", [(x - .0065, Z - .024), (x + .0065, Z - .024), (x + .0055, Z - L), (x - .0055, Z - L)], y - .0012, y + .0012, root, steel, bevel=.0006); prism(n + "_grip", rounded_rect(.019, .110, .008, 5, (x, Z - .083)), y - .0045, y + .0045, root, black, bevel=.002)
for i, x in enumerate(X): hook(i + 1, x)
y = Y - .019
for i, (x, R) in enumerate(((X[0], .046), (X[1], .037))): shaft(f"ladle_{i + 1}", x, .300); o = lathe(f"ladle_{i + 1}_cup", [(R * math.sin(t), -R * math.cos(t)) for t in (math.radians(90 * j / 12) for j in range(13))] + [((R - .0016) * math.sin(t), -(R - .0016) * math.cos(t)) for t in (math.radians(90 - 90 * j / 12) for j in range(13))], root, steel, 40, loc=(x, y - R + .0010, Z - .300 - .002), smooth=60)
shaft("skimmer", X[2], .290); R = .055; bm = bmesh.new()
for q in range(6): rr = R * (q + 1) / 6; bm_tube(bm, [(X[2] + rr * math.cos(t), y - .0100 * (1 - (rr / R) ** 2), Z - .290 - R + rr * math.sin(t)) for t in (2 * math.pi * j / 40 for j in range(40))], .0011 if q < 5 else .0022, 6, closed=True)
for q in range(12): t = 2 * math.pi * q / 12; bm_tube(bm, [(X[2] + s * R * math.cos(t), y - .0100 * (1 - s * s), Z - .290 - R + s * R * math.sin(t)) for s in (.10, .4, .7, 1)], .0010, 6)
from_bm("skimmer_net", bm, root, steel, smooth=60)
shaft("spatula", X[3], .270); prism("spatula_blade", [(X[3] - .012, Z - .262), (X[3] + .012, Z - .262), (X[3] + .036, Z - .290), (X[3] + .040, Z - .380), (X[3] - .040, Z - .380), (X[3] - .036, Z - .290)], y - .0010, y + .0010, root, steel, bevel=.0005)
bm = bmesh.new()
for q in range(6): t = math.pi * q / 6; c, s = math.cos(t), math.sin(t); bm_tube(bm, smooth_path([(X[4] + u * c, y + u * s, Z - z) for u, z in ((.004, .190), (.014, .250), (.028, .310), (.022, .352), (0, .366), (-.022, .352), (-.028, .310), (-.014, .250), (-.004, .190))], 5), .0010, 6)
from_bm("whisk_wires", bm, root, steel, smooth=60); rod("whisk_handle", .0080, .150, (X[4], y, Z - .119), root, steel, 20, bev=.002); tube("whisk_loop", [(X[4] + .0080 * math.cos(t), y, Z - .038 + .0080 * math.sin(t)) for t in (2 * math.pi * j / 20 for j in range(20))], .0016, root, steel, 8, closed=True)
for s in (-1, 1): loft(f"tongs_{'lr'[s > 0]}", [[Vector((X[5] + s * (.004 + g) + u, y + v, Z - z)) for u, v in rounded_rect(.0024, w, .0011, 3)] for g, z, w in ((0, .030, .012), (.004, .110, .018), (.012, .220, .016), (.014, .290, .014), (.006, .318, .024), (.002, .345, .026))], root, steel, smooth=50)
rod("tongs_pin", .0022, .020, (X[5], y, Z - .036), root, steel, 10, axis="x")
finish(a, {"02_utensils": dict(direction=(-.3, -1, .1), box=((-.34, -.12, 0), (.10, 0, .42)), lens=60)}, hero=(-.3, -1, .1))
