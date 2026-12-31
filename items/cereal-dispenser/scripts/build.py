"""Three clear jars of cereal on a brass stand, each with a turning knob and a spout. Stands on z = 0, front -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("cereal-dispenser"); r = random.Random(7)
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3); brass = mat("brass_brushed", "#c8a45c", .3, metal=1); clear = mat("acrylic", "#e8f0f0", .06, alpha=.08); black = mat("plastic_black", "#1f1f21", .45)
C = [mat("flakes", "#e0a040", .7, tex="food_skin.jpg"), mat("muesli", "#b08a58", .8, tex="food_skin.jpg"), mat("choco", "#5a3420", .7, tex="food_skin.jpg"), mat("raisin", "#4a2416", .4), mat("oat", "#e3cf9f", .8)]
box("base", (.560, .240, .022), (0, .010, .011), root, wood, bevel=.004, seg=3, grain="x")
for s, n in ((-1, "left"), (1, "right")): box(f"post_{n}", (.014, .014, .193), (s * .262, .050, .1185), root, brass, bevel=.002)
box("rail", (.538, .014, .014), (0, .050, .222), root, brass, bevel=.002)
for i, x in enumerate((-.172, 0, .172)):
    lathe(f"jar_{i + 1}", [(.030, .232), (.034, .236), (.070, .285), (.072, .292), (.072, .470), (.0695, .470), (.0695, .293), (.0675, .286), (.0325, .2385), (.030, .2365), (.030, .232)], root, clear, 56, loc=(x, .025, 0), smooth=40)
    lathe(f"lid_{i + 1}", [(0, .466), (.0690, .466), (.0690, .4705), (.0745, .4708), (.0745, .4785), (.0720, .4810), (.0150, .4830), (.0110, .4860), (.0125, .4980), (.0100, .5030), (0, .5035)], root, brass, 56, loc=(x, .025, 0), smooth=35)
    lathe(f"valve_{i + 1}", [(0, .180), (.024, .180), (.026, .183), (.034, .196), (.034, .240), (.031, .2415), (0, .2415)], root, black, 40, loc=(x, .025, 0), smooth=35)
    lathe(f"spout_{i + 1}", [(.0185, .150), (.0205, .150), (.0225, .1805), (.0185, .1805), (.0185, .150)], root, black, 32, loc=(x, .025, 0), smooth=35)
    k = empty(f"knob_{i + 1}", root, (x, -.0085, .212)); cyl(f"knob_{i + 1}_axle", .006, -.030, (x, -.0080, .212), root, brass, 18, axis="y")
    box(f"knob_{i + 1}_wing", (.052, .009, .016), (0, -.031, 0), root, brass, bevel=.003, seg=3, parent=k)
    bm = bmesh.new(); m = i; n = 40; rows = []
    for q, z in ((.0310, .2380), (.0660, .2855), (.0682, .2935), (.0682, .43 - .035 * i)): rows.append([bm.verts.new((q * math.cos(t), q * math.sin(t), z)) for t in (2 * math.pi * j / n for j in range(n))])
    for A, B in zip(rows, rows[1:]):
        for j in range(n): bm.faces.new((A[j], A[(j + 1) % n], B[(j + 1) % n], B[j])).material_index = m
    bm.faces.new(rows[0][::-1]).material_index = m; bm.faces.new(rows[-1]).material_index = m; top = .43 - .035 * i
    for q in range(330):                                    # pieces against the glass and on top
        t = r.uniform(0, 6.28)
        if q < 250: z = r.uniform(.292, top); p = (.0672 * math.cos(t), .0672 * math.sin(t), z); rot = (90 + r.uniform(-14, 14), r.uniform(0, 180), 0); rot = (90, 0, math.degrees(t) + 90)
        else: d = .064 * math.sqrt(r.random()); p = (d * math.cos(t), d * math.sin(t), top + .002); rot = (r.uniform(-30, 30), r.uniform(-30, 30), r.uniform(0, 360))
        size = ((.017, .013, .0030), (.010, .008, .0040), (.0115, .0115, .0070))[i]; F.blob(bm, size, p, rot, q, .16 if i < 2 else .04, 2, 1, m if i != 1 or q % 4 else (3 if q % 8 else 4))
    from_bm(f"cereal_{i + 1}", bm, root, C, loc=(x, .025, 0), smooth=60, uv=.05)
finish(a, {"02_spouts": dict(direction=(-.5, -1, .15), box=((-.27, -.08, .13), (.10, .06, .32)), lens=65), "03_jars": dict(direction=(.3, -1, .3), box=((-.10, -.06, .24), (.26, .10, .51)), lens=65)}, hero=(-.45, -1, .3))
