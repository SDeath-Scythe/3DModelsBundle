"""A white cake of five round tiers with gold bands and sugar flowers, on a small table with a long cloth. 0.9 m wide, 1.95 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("wedding-cake")
cl = mat("fabric_white", "#f5f2ea", .85, normal="linen_n.jpg", nstr=.2, sheen=.3, double=True); ic = mat("icing_white", "#faf6ee", .42, coat=.2); g = gold(); from cloth import skirt, outline_circle
H = .76; lathe("table_top", [(0, H - .028), (.438, H - .028), (.440, H - .024), (.440, H - .006), (.434, H), (0, H)], root, cl, 120, smooth=40); skirt("table_cloth", outline_circle(.446, 300), .004, H - .0050, root, cl, pleat=.085, depth=.018)
lathe("board", [(0, 0), (.330, 0), (.333, .003), (.333, .015), (.330, .018), (0, .018)], root, g, 96, loc=(0, 0, H + .0004)); z = H + .0188; r = random.Random(5); pts = []; n = 0
for k, (rad, h) in enumerate(((.290, .165), (.232, .215), (.178, .165), (.128, .205), (.082, .145))):
    lathe(f"tier_{k+1}", [(0, 0), (rad - .003, 0), (rad, .003), (rad, h - .012), (rad - .004, h - .004), (rad - .012, h), (0, h)], root, ic, 110, loc=(0, 0, z), smooth=50)
    bm = bmesh.new(); q = round(2 * math.pi * rad / .0135)
    for i in range(q): t = 2 * math.pi * i / q; blob(bm, (.0125, .0125, .0125), (rad * math.cos(t) + .004 * math.cos(t), rad * math.sin(t) + .004 * math.sin(t), z + .0070), lump=0, sub=1)
    from_bm(f"pearls_{k+1}", bm, root, ic, smooth=60)
    if k in (1, 3):                                                    # upright gold lines on the two tall tiers
        bm = bmesh.new(); q = 40 if k == 1 else 24
        for i in range(q): t = 2 * math.pi * i / q; bm_cyl(bm, .0022, z + .020, z + h - .016, 8, (rad * math.cos(t), rad * math.sin(t), 0), .0006)
        from_bm(f"gold_lines_{k+1}", bm, root, g, smooth=50)
    else: lathe(f"gold_band_{k+1}", [(rad + .0002, h * .46), (rad + .0022, h * .47), (rad + .0022, h * .60), (rad + .0002, h * .61), (rad + .0002, h * .46)], root, g, 110, loc=(0, 0, z))
    z += h + .0003
    if k < 4:                                                          # a garland that winds up round the tiers
        nr = (.232, .178, .128, .082)[k]
        for i in range(9 - k): t = math.radians(250 + 78 * k + (i - (8 - k) / 2) * (15 + 6 * k)); w = (nr + rad) / 2; pts.append(((w * math.cos(t), w * math.sin(t), z + .006), (math.cos(t) * .8, math.sin(t) * .8, .75)))
flowers("garland", pts, root, 4, (.055, .085), green=1.2, leafs=(.04, .07), sink=0); top = [(Vector((0, 0, z - .018)) + d * .050, d) for p, d in on_ball(1, 16, zmin=.05)]; flowers("top", top, root, 9, (.055, .075), green=1, leafs=(.04, .06), sink=.1)
finish(a, {"02_tiers": dict(direction=(-.3, -1, .2), box=((-.3, -.3, .8), (.3, .1, 1.35)), lens=70), "03_top": dict(direction=(-.3, -1, .4), box=((-.15, -.15, 1.45), (.15, .1, 1.75)), lens=75)}, hero=(-.45, -1, .2))
