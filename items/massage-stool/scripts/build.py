"""A round stool on wheels for the person who gives the massage."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("massage-stool")
st, top, bk = steel(), mat("leather_cream", "#e9e0d0", .55, normal="velvet_n.jpg", nstr=.15, coat=.1), dark()
lathe("seat", [(0, .470), (.150, .470), (.172, .478), (.182, .500), (.182, .516), (.168, .538), (.130, .548), (0, .550)], root, top, 56)
cyl("seat_plate", .140, .010, (0, 0, .4598), root, st, 48, bev=.002); cyl("column_top", .016, .215, (0, 0, .2450), root, st, 28); cyl("column_low", .024, .190, (0, 0, .0900), root, bk, 28, bev=.002)
lathe("foot_ring_hub", [(.0242, .200), (.034, .200), (.034, .226), (.0242, .226), (.0242, .200)], root, st, 32)
tube("foot_ring", [(.155 * math.cos(2 * math.pi * i / 48), .155 * math.sin(2 * math.pi * i / 48), .213) for i in range(48)], .0090, root, st, 14, closed=True)
for i in range(5):
    t = 2 * math.pi * i / 5 + .3; c, s = math.cos(t), math.sin(t)
    if i % 2 == 0 or i == 1: tube(f"foot_spoke_{i+1}", [(.033 * c, .033 * s, .213), (.150 * c, .150 * s, .213)], .0055, root, st, 12)
    rings = []
    for d, h, w in ((.010, .050, .040), (.110, .040, .034), (.215, .022, .026)): rings.append([(d * c - u * w / 2 * s, d * s + u * w / 2 * c, .078 - (.0 if d < .1 else .006) + v * h / 2 - (.012 if d > .2 else 0)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    loft(f"leg_{i+1}", rings, root, st, smooth=0, loc=(0, 0, .010 + .0005 * i)); x, y = .205 * c, .205 * s
    cyl(f"wheel_pin_{i+1}", .005, .020, (x, y, .0480), root, st, 12)
    for q in (-1, 1): tube(f"wheel_{i+1}_{1 if q < 0 else 2}", [(x - q * .0030 * s, y + q * .0030 * c, .0240), (x - q * .0170 * s, y + q * .0170 * c, .0240)], .0240, root, bk, 28)
    box(f"wheel_cover_{i+1}", (.030, .005, .026), (x, y, .0370), root, st, bevel=.001).rotation_euler.z = t
finish(a, {"02_wheels": dict(direction=(-.4, -1, .5), box=((-.2, -.2, 0), (.2, .2, .12)), lens=65)}, hero=(-.5, -1, .5))
