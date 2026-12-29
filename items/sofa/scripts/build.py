"""Three seat apartment sofa: button tufted back, three seat cushions, padded arms and short dark feet."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H, ARM = 2.06, .86, .84, .62
AW, SEAT = .19, .44

a = args()
root = start("sofa")
fab = mat("fabric_sofa", "#8b8d90", .9, normal="linen_n.jpg", nstr=.4, sheen=.2)
wood = mat("wood_dark", "#3a2b23", .5)
def rr(w, d, r, z, cx=0, cy=0): return [Vector((x + cx, y + cy, z)) for x, y in rounded_rect(w, d, min(r, w * .48, d * .48), 8)]
def pad(name, w, d, z0, z1, cx, cy, r=.045, crown=.012, n=0):
    h = z1 - z0
    return loft(name, [rr(w - .05, d - .05, r * .7, z0, cx, cy), rr(w - .012, d - .012, r, z0 + .010, cx, cy), rr(w, d, r, z0 + min(.035, h * .3), cx, cy), rr(w, d, r, z1 - min(.040, h * .3), cx, cy),
                      rr(w - .014, d - .014, r, z1 - .012, cx, cy), rr(w - .050, d - .050, r * .8, z1 - .001, cx, cy), rr(w - .13, d - .13, r * .8, z1 + crown * .55, cx, cy), rr(max(.02, w - .28), max(.02, d - .28), r * .4, z1 + crown, cx, cy)], root, fab, uv=.3, smooth=70)
pad("base", W - 2 * AW + .004, D - .040, .100, SEAT - .145, 0, 0, r=.012, crown=0)
IW = W - 2 * AW
for i in range(3): pad(f"seat_cushion_{i+1}", IW / 3 - .003, .610, SEAT - .1440, SEAT, -IW / 2 + IW / 3 * (i + .5), -D / 2 + .010 + .305, r=.04, crown=.016)
for sx, s in ((-1, "left"), (1, "right")): pad(f"arm_{s}", AW - .003, D - .02, .100, ARM, sx * (W / 2 - AW / 2), 0, r=.05, crown=.010)
# back: one pad with buttons pulled in on a diamond pattern
BW, z0, z1 = IW + .008, SEAT - .06, H
bx = [(-BW / 2 + BW / 9 * (k + .5) if r % 2 == 0 else -BW / 2 + BW / 9 * (k + 1), z0 + .115 + .125 * r) for r in range(3) for k in range(9 if r % 2 == 0 else 8)]
yf, yb = .195, D / 2 - .010
def dent(x, z):
    d = min(math.hypot(x - px, z - pz) for px, pz in bx)
    return .024 * math.exp(-(d / .030) ** 2) + .010 * math.exp(-(d / .070) ** 2)
nx_, nz_ = 150, 40
bm = bmesh.new(); g = []
for j in range(nz_ + 1):
    k = j / nz_; row = []
    for i in range(nx_ + 1):
        x = -BW / 2 + BW * i / nx_; z = z0 + (z1 - .045 - z0) * k
        ed = min(1, (x + BW / 2) / .05, (BW / 2 - x) / .05); ez = min(1, k * 8)
        y = yf + .075 * k + dent(x, z) + .022 * (1 - math.sqrt(max(0, 1 - (1 - ed) ** 2))) + .015 * (1 - ez)
        row.append(bm.verts.new((x, y, z)))
    g.append(row)
g.insert(0, [bm.verts.new((v.co.x, v.co.y, SEAT - .1445)) for v in g[0]])      # down to the base, behind the cushions
for t in (18, 36, 54, 72, 90):                          # over the top
    b = math.radians(t); row = []
    for i in range(nx_ + 1):
        p = g[nz_ + 1][i].co; ed = min(1, (p.x + BW / 2) / .05, (BW / 2 - p.x) / .05); rnd_ = .018 * (1 - math.sqrt(max(0, 1 - (1 - ed) ** 2)))
        row.append(bm.verts.new((p.x, p.y + .050 * (1 - math.cos(b)), p.z + (.045 - rnd_) * math.sin(b))))
    g.append(row)
top = g[-1]
for t in (18, 36, 54, 72, 90):
    b = math.radians(t); g.append([bm.verts.new((v.co.x, yb - .040 + .040 * math.sin(b), v.co.z - .040 * (1 - math.cos(b)))) for v in top])
g.append([bm.verts.new((v.co.x, yb, SEAT - .1445)) for v in top])
for r0, r1 in zip(g, g[1:]):
    for i in range(nx_): bm.faces.new((r0[i], r0[i + 1], r1[i + 1], r1[i]))
bm.faces.new([v for v in g[0][::-1]] + [v for v in g[-1]])
for i in (0, nx_): bm.faces.new([r[i] for r in g] if i == 0 else [r[i] for r in g][::-1])
from_bm("back", bm, root, fab, uv=.3, smooth=50)
bb = bmesh.new()
for px, pz in bx:
    k = (pz - z0) / (z1 - .045 - z0); y = yf + .075 * k + dent(px, pz)
    b2 = bmesh.new(); bmesh.ops.create_uvsphere(b2, u_segments=14, v_segments=8, radius=.0125); b2.transform(Matrix.Translation((px, y - .0055, pz)) @ Matrix.Diagonal((1, .5, 1, 1)))
    me = bpy.data.meshes.new("t"); b2.to_mesh(me); b2.free(); bb.from_mesh(me); bpy.data.meshes.remove(me)
from_bm("back_buttons", bb, root, fab, uv=.3, smooth=60)
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): lathe(f"foot_{i+1}", [(0, 0), (.020, 0), (.022, .003), (.030, .0990), (0, .0990)], root, wood, 24, loc=(sx * (W / 2 - .09), sy * (D / 2 - .09), 0))

finish(a, {
    "02_closeup_tufting": dict(direction=(-.4, -1, .3), box=((-.5, .1, .45), (.2, .4, .85)), lens=65),
    "03_arm": dict(direction=(-.6, -1, .5), box=((-1.04, -.43, 0), (-.5, .1, .66)), lens=60),
}, hero=(-.5, -1, .38))
