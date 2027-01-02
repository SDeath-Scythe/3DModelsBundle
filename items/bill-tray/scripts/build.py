"""A small oak tray that brings the bill: a dark folder that opens, a printed receipt and two wrapped mints."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("bill-tray")
o = oak(); lea = mat("leather_green", "#33443a", .65, normal="paint_n.jpg", nstr=.25); pa, ink = mat("paper_white", "#fbf9f4", .8), mat("print_ink", "#3a3a3c", .7); W, D = .240, .160
bm = bmesh.new(); R = []
for g, z in ((.004, 0), (0, .004), (0, .0160), (.0015, .0180), (.0045, .0180), (.0070, .0160), (.0100, .0072), (.0150, .0060)): R.append([bm.verts.new((x, y, z)) for x, y in rounded_rect(W - 2 * g, D - 2 * g, .022 - g, 8)])
for u, v in zip(R, R[1:]): [bm.faces.new((u[j], u[(j + 1) % len(u)], v[(j + 1) % len(u)], v[j])) for j in range(len(u))]
bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); ob = from_bm("tray", bm, root, o, smooth=40); z = .0062
fx, fw, fd = -.016, .156, .104; x0 = fx - fw / 2
top("folder_back", [(fx + x, y) for x, y in rounded_rect(fw, fd, .006, 5)], z, z + .0024, root, lea, bevel=.0006, uv=.15)
top("receipt", [(fx + .006 + x, y) for x, y in rounded_rect(.128, .078, .001, 2)], z + .0026, z + .0030, root, pa, bevel=0)
def word(n, t, s, x, y, al="LEFT"):
    """Flat print that reads when you stand in front of the tray, with the lines running along x."""
    ob = solid(n, t, s, .0003, root, ink, (0, 0, 0)); b = [v.co.copy() for v in ob.data.vertices]; w = min(v.x for v in b) if al == "LEFT" else max(v.x for v in b) if al == "RIGHT" else 0
    for v in ob.data.vertices: c = v.co; v.co = Vector((x + c.x - w, y + c.z, z + .00322 - c.y * 1.0))
    return ob
L = [("2 x Flat white", "44"), ("1 x French toast", "58"), ("1 x Orange juice", "26"), ("Total", "128")]
word("receipt_title", "Thank you", .0078, fx + .006, .0290, "CENTER")
for i, (t, p) in enumerate(L): y = .0155 - .0120 * i - (.0030 if i == 3 else 0); word(f"receipt_item_{i+1}", t, .0060, fx - .050, y); word(f"receipt_price_{i+1}", p, .0060, fx + .062, y, "RIGHT")
box("receipt_line", (.112, .0006, .0002), (fx + .006, -.0165, z + .0032), root, ink, bevel=0)
P = empty("cover", root, (x0, 0, z + .0042)); top("folder_cover", [(fw / 2 + x, y) for x, y in rounded_rect(fw, fd, .006, 5)], 0, .0024, root, lea, bevel=.0006, uv=.15).parent = P
rod("folder_spine", .0029, fd - .004, (x0 - .0020, 0, z + .0031), root, lea, 12, axis="y")
ob = solid("cover_word", "The bill", .0130, .0004, root, mat("print_gold", "#c8a24a", .35, metal=.8), (0, 0, 0)); ob.parent = P
for v in ob.data.vertices: c = v.co; v.co = Vector((fw / 2 + c.x, c.z, .0026 - c.y))
def mint(n, x, y, a_, c):
    """A round mint in paper that is twisted at both ends."""
    m_ = mat(f"mint_{c[1:]}", c, .5); K = [(0, -.0165), (.0062, -.0160), (.0050, -.0115), (.0016, -.0090), (.0060, -.0066), (.0082, -.0025), (.0082, .0025), (.0060, .0066), (.0016, .0090), (.0050, .0115), (.0062, .0160), (0, .0165)]
    ob = lathe(n, K, root, m_, 20, smooth=35)
    for v in ob.data.vertices: q = 1 + .22 * math.sin(6 * math.atan2(v.co.y, v.co.x)) * (abs(v.co.z) > .0095); v.co = Vector((v.co.x * q, v.co.y * q * .82, v.co.z))
    ob.data.transform(Matrix.Translation((x, y, z + .0072)) @ Matrix.Rotation(a_, 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "Y") @ Matrix.Rotation(math.pi / 2, 4, "Z"))
mint("mint_1", .0880, .030, 1.25, "#efe9dc"); mint("mint_2", .0860, -.018, 1.9, "#a9c4b0")
finish(a, {"02_closeup_folder": dict(direction=(-.2, -1, .9), box=((-.10, -.055, 0), (.07, .055, .02)), lens=70),
           "03_folder_open": dict(direction=(-.15, -1, 1.5), box=((-.24, -.085, 0), (.12, .085, .02)), lens=60, pose=(0,))}, hero=(-.45, -1, .75))
