"""Wooden coat stand: turned post, six curved hooks in two rows, four curved legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

H = 1.78

a = args()
root = start("coat-stand")
wood = mat("wood_walnut", "#c9b0a0", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25, coat=.15)
felt = mat("plastic_black", "#23211f", .7)

lathe("post", [(0, .215), (.012, .216), (.020, .224), (.022, .24), (.0225, .48), (.019, .50), (.026, .515), (.026, .525), (.019, .54), (.0205, .57), (.0195, 1.36),
               (.018, 1.40), (.0245, 1.415), (.0245, 1.425), (.019, 1.44), (.0205, 1.47), (.0205, 1.66), (.017, 1.68), (.012, 1.69), (.016, 1.70), (.026, 1.72),
               (.0285, 1.742), (.024, 1.764), (.0165, H - .0085), (.0085, H - .0018), (0, H)], root, wood, 40, uv=.6, smooth=50)
def curved(name, pts, r0, r1, ang, z, taper=None, n=10):
    P = smooth_path([Vector(p) for p in pts], n)
    rings = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        n_ = Vector((-t.z, 0, t.x)); k = i / (len(P) - 1); r = r0 + (r1 - r0) * k
        rings.append([p + n_ * (r * 1.15 * math.cos(b)) + Vector((0, r * math.sin(b), 0)) for b in [2 * math.pi * j / 16 for j in range(16)]])
    return loft(name, rings, root, wood, dome=r1 * .9, loc=(0, 0, z), rot=(0, 0, ang), uv=.4, smooth=60)
for i in range(4):
    t = math.radians(45 + 90 * i)
    curved(f"leg_{i+1}", [(.014, 0, .44), (.050, 0, .43), (.085, 0, .33), (.105, 0, .19), (.150, 0, .075), (.222, 0, .0215)], .0135, .0115, t, 0)
    cyl(f"glide_{i+1}", .008, .010, (.226 * math.cos(t), .226 * math.sin(t), 0), root, felt, 16)
for k, (z, n_, off, L) in enumerate(((1.60, 4, 0, .150), (1.30, 3, 30, .105))):
    for i in range(n_):
        t = math.radians(off + 360 / n_ * i)
        curved(f"hook_{'upper' if k == 0 else 'lower'}_{i+1}", [(.012, 0, 0), (.05, 0, -.030), (L * .72, 0, -.028), (L, 0, .035), (L + .012, 0, .085)], .0105, .0085, t, z)

finish(a, {
    "02_closeup_hooks": dict(direction=(-.4, -1, .35), box=((-.17, -.17, 1.5), (.17, .17, 1.78)), lens=70),
    "03_legs": dict(direction=(-.4, -1, .5), box=((-.24, -.24, 0), (.24, .24, .5)), lens=65),
}, hero=(-.4, -1, .25))
