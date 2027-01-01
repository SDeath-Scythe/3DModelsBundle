"""A tall thin mast with two antennas and a small red lamp on top, held by three wires. 2.0 m wide, 4.2 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("antenna-mast")
z, al = zinc(), alu(); box("foot", (.30, .30, .012), (0, 0, .0062), root, z, bevel=.002); bolts("foot_bolts", [(sx * .11, sy * .11, .0124) for sx in (-1, 1) for sy in (-1, 1)], .011, .011, root, z)
cyl("mast_low", .030, 2.30, (0, 0, .0126), root, z, 28); cyl("mast_high", .021, 1.70, (0, 0, 2.3128), root, z, 24); lathe("mast_joint", [(.0304, 2.20), (.038, 2.20), (.038, 2.34), (.0214, 2.34), (.0214, 2.3132), (.0304, 2.3120)], root, z, 28)
lathe("lamp_foot", [(0, 0), (.028, 0), (.028, .016), (0, .016)], root, steel("dark"), 28, loc=(0, 0, 4.0130)); lathe("lamp", [(0, 0), (.024, 0), (.025, .030), (.018, .052), (0, .060)], root, glow("red", "#ff3a2c", 4), 28, loc=(0, 0, 4.0292))
for i in range(3):
    t = math.radians(90 + 120 * i); A = (.030 * math.cos(t), .030 * math.sin(t), 2.16); E_ = (1.02 * math.cos(t), 1.02 * math.sin(t), .065); tube(f"wire_{i+1}", [A, E_], .0026, root, z, 6); box(f"anchor_{i+1}", (.24, .24, .090), (1.02 * math.cos(t), 1.02 * math.sin(t), .0452), root, mat("concrete", "#b9b5ab", .9), bevel=.010, seg=3)
    u = Vector(E_) - Vector(A); m_ = Vector(A) + u * .88; tube(f"strainer_{i+1}", [m_, m_ + u.normalized() * .12], .0075, root, z, 8)
def comb(nm, h, n, L, turn):                                           # a row of thin rods on one bar
    p = empty(nm, root, (0, 0, h)); p.rotation_euler = (0, 0, math.radians(turn)); box(nm + "_boom", (.020, L, .020), (0, -L / 2 + .18, .0), root, al, bevel=.002, parent=p).location.x += .0420; box(nm + "_clamp", (.060, .060, .060), (.0100, 0, 0), root, steel("dark"), bevel=.004, parent=p); bm = bmesh.new()
    for i in range(n): y = .15 - (L - .06) * i / (n - 1); w = (.46 if i == 0 else .40 - .018 * i); bm_tube(bm, [(.042 - w / 2, y, .0146), (.042 + w / 2, y, .0146)], .0044, 8)
    from_bm(nm + "_rods", bm, root, al, smooth=40, parent=p); box(nm + "_box", (.060, .040, .030), (.042, .060, -.0256), root, rubber(), bevel=.003, parent=p)
comb("antenna_high", 3.55, 11, 1.10, 10); comb("antenna_low", 2.85, 8, .85, -55)
tube("cable", [(-.026, -.006, 3.50), (-.027, -.006, 2.42), (-.036, -.010, 2.30), (-.036, -.010, .05)], .0045, root, rubber(), 8)
finish(a, {"02_antennas": dict(direction=(-.6, -1, .55), box=((-.5, -.9, 2.7), (.5, .3, 4.1)), lens=60)}, hero=(-.6, -1, .32))
