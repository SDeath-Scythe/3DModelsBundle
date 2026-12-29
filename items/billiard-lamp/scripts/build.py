"""Hanging billiard lamp: a brass bar with three green glass shades on two chains. It hangs from the ceiling at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("billiard-lamp")
brass = mat("metal_brass", "#b98d43", .26, metal=1)
green = mat("glass_green", "#0f5a36", .12, coat=.7)
inner = mat("shade_white", "#f7f3e8", .5, emit="#fff0d2", estr=.35)
bulb = mat("light_warm", "#fff3dc", .4, emit="#ffd9a0", estr=5)
Z = -.82                                                   # height of the bar under the ceiling
cyl("bar", .011, 1.10, (-.55, 0, Z), root, brass, 24, axis="x")
for sx, s in ((-1, "left"), (1, "right")):
    lathe(f"bar_end_{s}", [(0, -.012), (.010, -.010), (.016, 0), (.010, .012), (0, .016)], root, brass, 24, loc=(sx * .556, 0, Z), axis="x")
    x = sx * .28
    lathe(f"ceiling_cup_{s}", [(0, -.0003), (.045, -.0003), (.045, -.006), (.030, -.022), (.008, -.030), (0, -.030)], root, brass, 36, loc=(x, 0, 0))
    lathe(f"bar_ring_{s}", [(.0112, -.012), (.018, -.012), (.018, .012), (.0112, .012), (.0112, -.012)], root, brass, 24, loc=(x, 0, Z), axis="x")
    # chain: links turned a quarter against each other
    bm = bmesh.new(); L, hw, n = .034, .0065, 0; z = -.026
    N = round((-.026 - (Z + .018 + .004)) / .0262); st = (-.026 - (Z + .014)) / N
    for k in range(N):
        zc = z - st * (k + .5); h = L / 2 - .0022
        pts = [Vector((hw * math.cos(t), 0, (h - hw) * (1 if math.sin(t) > 0 else -1) + hw * math.sin(t))) for t in [math.radians(15 + 30 * i) for i in range(12)]]
        if k % 2: pts = [Vector((0, p.x, p.z)) for p in pts]
        bm_tube(bm, [p + Vector((0, 0, zc)) for p in pts], .0018, 6, closed=True)
    from_bm(f"chain_{s}", bm, root, brass, loc=(x, 0, 0), smooth=60)
for i, x in enumerate((-.42, 0, .42)):
    zt = Z - .055
    lathe(f"holder_{i+1}", [(0, Z - .0112), (.010, Z - .0112), (.010, Z - .040), (.026, Z - .050), (.030, zt - .012), (0, zt - .012)], root, brass, 32, loc=(x, 0, 0))
    o = [(.0302, zt - .002), (.045, zt - .012), (.080, zt - .045), (.118, zt - .085), (.150, zt - .125), (.166, zt - .158), (.170, zt - .172)]
    p = smooth_path([Vector((r, 0, z)) for r, z in o], 4); O = [(q.x, q.z) for q in p]
    lathe(f"shade_{i+1}", [(.0302, zt - .0050)] + O + [(r - .0022, z - .0006) for r, z in O[::-1]][:1], root, green, 64, loc=(x, 0, 0))
    lathe(f"shade_inside_{i+1}", [(r - .0024, z - .0012) for r, z in O[::-1]] + [(.0285, zt - .0050)], root, inner, 64, loc=(x, 0, 0))
    lathe(f"shade_rim_{i+1}", [(.1668, zt - .1705), (.1715, zt - .1705), (.1722, zt - .1735), (.1700, zt - .1765), (.1668, zt - .1755), (.1668, zt - .1705)], root, brass, 64, loc=(x, 0, 0))
    lathe(f"bulb_{i+1}", [(0, zt - .128), (.012, zt - .126), (.024, zt - .115), (.029, zt - .098), (.026, zt - .080), (.016, zt - .058), (.013, zt - .0123), (0, zt - .0123)], root, bulb, 28, loc=(x, 0, 0))
finish(a, {
    "02_closeup_shade": dict(direction=(-.5, -1, -.35), box=((-.62, -.18, Z - .24), (-.2, .18, Z + .04)), lens=65),
    "03_chain": dict(direction=(-.5, -1, -.1), box=((-.36, -.05, -.24), (-.2, .05, 0)), lens=70),
}, hero=(-.6, -1, -.12), lift=3)
