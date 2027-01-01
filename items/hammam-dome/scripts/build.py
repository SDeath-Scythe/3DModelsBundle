"""The dome over a hammam, seen from both sides: plaster, with star shaped colored glass that lets the light in. The square rim closes the ceiling round it; 2.60 m wide."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
from spa import *
from play import holed, round_
a = args()
root = start("hammam-dome")
pl, out = plaster(), mat("plaster_white", "#efeae0", .85, normal="paint_n.jpg", nstr=.3)
RI, RO, Z0, RISE = 1.08, 1.17, .0500, .92; S = 1.30; n = 96
bm = bmesh.new(); ci, sq = [], []
for i in range(n):
    t = 2 * math.pi * (i + .5) / n; c, s = math.cos(t), math.sin(t); k = S / max(abs(c), abs(s)); ci.append((RI + .02) * 1 * Vector((c, s, 0))); sq.append(Vector((c * k, s * k, 0)))
for q in range(4):                                                     # the corners of the square get a point of their own
    t = math.pi / 4 + q * math.pi / 2; i = min(range(n), key=lambda i: (sq[i] - Vector((S * math.copysign(1, math.cos(t)), S * math.copysign(1, math.sin(t)), 0))).length); sq[i] = Vector((S * math.copysign(1, math.cos(t)), S * math.copysign(1, math.sin(t)), 0))
V = [[bm.verts.new(p + Vector((0, 0, z))) for p in r] for z in (Z0, Z0 + .10) for r in (ci, sq)]
for i in range(n):
    j = (i + 1) % n
    for q in ((V[0][i], V[0][j], V[1][j], V[1][i]), (V[2][i], V[3][i], V[3][j], V[2][j]), (V[1][i], V[1][j], V[3][j], V[3][i]), (V[0][i], V[2][i], V[2][j], V[0][j])): bm.faces.new(q)
from_bm("rim", bm, root, pl)
arcs = lambda r, h, z, k=14: [(r * math.cos(math.pi / 2 * i / k), z + h * math.sin(math.pi / 2 * i / k)) for i in range(k + 1)]
DR = .16                                                               # the upright part under the curve
inner = [(RI, Z0 + .002)] + arcs(RI, RISE - DR, Z0 + DR)[:-1] + [(0, Z0 + RISE)]; outer = [(RO, Z0 + .090)] + arcs(RO, RISE - DR + .085, Z0 + DR)[:-1] + [(0, Z0 + RISE + .085)]
lathe("dome", inner[::-1] + outer, root, pl, 96, smooth=40)
holed("drum", [(-1.27, -1.27), (1.27, -1.27), (1.27, 1.27), (-1.27, 1.27)], [round_(1.11, n=64)], .1492, .42, root, out, plane="xy", bevel=.004)      # the two parts seen only from the roof: they close the hole round the dome
holed("roof_curb", [(-1.28, -1.28), (1.28, -1.28), (1.28, 1.28), (-1.28, 1.28)], [round_(1.06, n=64)], .40, .56, root, out, plane="xy", bevel=.012)
lathe("moulding", [(RI + .10, Z0 - .0005), (RI + .085, 0), (RI + .03, 0), (RI - .005, .018), (RI - .012, .040), (RI - .030, .060), (RI - .030, .085), (RI - .012, .100), (RI + .0005, .110), (RI + .0005, Z0 + .0005), (RI + .10, Z0 - .0005)], root, carved(), 96, smooth=40)
glass = [mat("glass_star_aqua", "#9fe0da", .2, emit="#8fd8d0", estr=1.6), mat("glass_star_amber", "#f6c877", .2, emit="#f2b75a", estr=1.6)]
B = [bmesh.new(), bmesh.new(), bmesh.new()]
def put(bm, pts, h0, h1, M):
    f = bm_prism(bm, pts, h0, h1, plane="xy"); vs = {v for g in f for v in g.verts}
    for v in vs: v.co = M @ v.co
rows = [(17, 10, .125), (40, 8, .110), (63, 5, .092)]
for q, (el, k, r) in enumerate(rows):
    for i in range(k):
        az = 2 * math.pi * (i + .5 * (q % 2)) / k; e = math.radians(el)
        p = Vector((RI * math.cos(e), 0, Z0 + DR + (RISE - DR) * math.sin(e))); nrm = Vector((math.cos(e) / RI, 0, math.sin(e) / (RISE - DR))).normalized()
        M = Matrix.Rotation(az, 4, "Z") @ Matrix.Translation(p) @ nrm.to_track_quat("Z", "Y").to_matrix().to_4x4()
        put(B[(i + q) % 2], star(r, .72), -.012, .100, M); ring_ = star(r * 1.20, .76); put(B[2], ring_, -.006, .094, M)
M = Matrix.Translation((0, 0, Z0 + RISE)); put(B[0], star(.140, .72), -.012, .100, M); put(B[2], star(.165, .76), -.006, .094, M)
from_bm("stars_aqua", B[0], root, glass[0]); from_bm("stars_amber", B[1], root, glass[1]); from_bm("star_frames", B[2], root, out)
lathe("finial", [(0, .099), (.045, .099), (.050, .106), (.022, .118), (.012, .140), (.030, .165), (.036, .190), (.026, .215), (.010, .228), (.008, .245), (.018, .262), (.018, .275), (.006, .295), (0, .330)], root, brass(), 28, loc=(0, 0, Z0 + RISE))
finish(a, {"02_from_below": dict(direction=(-.15, -.25, -1), box=((-1.1, -1.1, 0), (1.1, 1.1, .9)), lens=45),
           "03_stars": dict(direction=(-.4, -1, .5), box=((-.5, -1.1, .2), (.5, -.6, .9)), lens=65)}, hero=(-.5, -1, .6), lift=4)
