"""Black frying pan with sliced peppers, courgettes and mushrooms cooking in it. The handle points to +X. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("frying-pan"); r = random.Random(4)
iron = mat("pan_black", "#222223", .45, metal=.5); steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); grip = mat("plastic_black", "#1f1f21", .5)
M = [mat("pepper_red", "#b4301c", .25, coat=.4), mat("pepper_yellow", "#e9ac25", .25, coat=.4), mat("courgette_skin", "#40662c", .4), mat("courgette_in", "#dcdf9c", .45, tex="food_skin.jpg"), mat("mushroom", "#c9a57c", .6, tex="food_skin.jpg"), mat("leaf_green", "#4f8a34", .5)]
lathe("pan", [(0, 0), (.108, 0), (.114, .003), (.128, .020), (.142, .044), (.1435, .0455), (.1405, .0450), (.125, .021), (.112, .006), (0, .004)], root, iron, 72, smooth=45)
sec = lambda x, z, w, h: [Vector((x, u, z + v)) for u, v in rounded_rect(w, h, h * .45, 5)]
loft("arm", [sec(.1345, .032, .030, .007), sec(.150, .040, .028, .007), sec(.190, .060, .022, .007), sec(.215, .067, .020, .008)], root, steel, smooth=45); loft("handle", [sec(.205, .064, .021, .012), sec(.230, .070, .026, .017), sec(.300, .083, .028, .018), sec(.360, .092, .024, .016), sec(.372, .094, .014, .010)], root, grip, smooth=50)
for i, y in enumerate((-.008, .008)): F_ = lathe(f"rivet_{i + 1}", [(0, .0045), (.0042, .0045), (.0030, .0008), (0, 0)], root, steel, 16, loc=(.130, y, .035), axis="x", smooth=45)
bm = bmesh.new()
for q in range(74):
    t = q * 2.39996; d = .098 * math.sqrt((q + .5) / 74); x, y, z = d * math.cos(t), d * math.sin(t), .008 + .013 * r.random(); e = (r.uniform(-24, 24), r.uniform(-24, 24), r.uniform(0, 360)); k = r.randrange(5)
    if k == 2: F.disc(bm, .0175, .0055, (x, y, z), e, 2, 3, 20)
    elif k == 3: F.blob(bm, (.026, .026, .015), (x, y, z + .003), e, q, .04, 1.5, 2, 4, flat=.1)
    else:
        b = bmesh.new(); bm_box(b, (.044, .009, .0050), (0, 0, 0), bevel=.0018, seg=2)
        for v in b.verts: v.co.z += 8 * v.co.x ** 2; v.co.y += 6 * v.co.x ** 2
        b.transform(F.place((x, y, z + .002), e)); F.add(bm, b, k % 2)
for q in range(8): t = q * 2.4; F.leaf(bm, .018, .010, (.07 * math.sqrt(q / 8) * math.cos(t), .07 * math.sqrt(q / 8) * math.sin(t), .026), (0, -10, r.uniform(0, 360)), q, 5)
from_bm("vegetables", bm, root, M, smooth=60, uv=.08)
finish(a, {"02_in_the_pan": dict(direction=(-.3, -1, 1.2), box=((-.13, -.13, .0), (.13, .13, .05)), lens=70)}, hero=(-.4, -1, .8))
