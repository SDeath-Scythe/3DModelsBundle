"""White shower tray with a raised edge, a gentle fall and a chrome drain. Floor item, back on +Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 1.20, .80, .075

a = args()
root = start("shower-tray")
china = mat("ceramic_white", "#f3f3f0", .16, coat=.4)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
dark = mat("hole_dark", "#101112", .8)

def rr(g, r, z):
    P = [Vector((x, y, z)) for x, y in rounded_rect(W - 2 * g, D - 2 * g, r, 8)]; out = []
    for i, p in enumerate(P):                               # extra points along the straight sides, so the fall is round at the drain
        out.append(p)
        if i % 9 == 8: out += [p.lerp(P[(i + 1) % len(P)], j / 16) for j in range(1, 16)]
    return out
DX, DY = 0, .20                         # drain place
R = [rr(.002, .010, 0), rr(0, .012, .002), rr(0, .012, H - .007), rr(.002, .012, H - .002), rr(.007, .012, H), rr(.046, .040, H), rr(.052, .042, H - .002), rr(.060, .045, H - .010), rr(.066, .048, H - .022), rr(.076, .052, H - .031), rr(.095, .060, H - .036)]
last = R[-1]
C = [Vector((DX, DY, H - .048)) + Vector((p.x - DX, p.y - DY, 0)).normalized() * .062 for p in last]
for t in (.75, .5, .25, 0): R.append([q.lerp(p, t) for p, q in zip(last, C)])
R.append([Vector((DX + .3 * (q.x - DX), DY + .3 * (q.y - DY), H - .048)) for q in C])
loft("tray", R, root, china, uv=.6, smooth=50)
z = H - .048
lathe("drain_ring", [(.040, .0002), (.054, .0002), (.055, .0014), (.053, .0028), (.043, .0032), (.040, .0022), (.040, .0002)], root, chrome, 48, loc=(DX, DY, z))
cyl("drain_well", .0402, .0012, (DX, DY, z + .0003), root, dark, 40)
lathe("drain_cap", [(0, .0034), (.0350, .0034), (.0362, .0042), (.0355, .0056), (0, .0066)], root, chrome, 48, loc=(DX, DY, z))

finish(a, {
    "02_closeup_drain": dict(direction=(-.4, -1, .9), box=((-.12, .08, .02), (.12, .36, .06)), lens=70),
    "03_edge": dict(direction=(-.7, -1, .5), box=((-.6, -.4, 0), (-.35, -.2, .08)), lens=70),
}, hero=(-.55, -1, .75))
