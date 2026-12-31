"""Hotel kitchen range: six gas burners with iron grates over two ovens. The oven doors open. The back is on y = 0, the front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("gas-range")
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5); iron = mat("cast_iron", "#1d1d1e", .65, metal=.4); glass = mat("glass_dark", "#17191b", .06, coat=.6); brass = mat("brass_brushed", "#c8a45c", .3, metal=1); mark = mat("paint_white", "#eeeeea", .5)
W, D, H = 1.200, .800, .880
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): lathe(f"leg_{i + 1}", [(0, 0), (.026, 0), (.026, .008), (.018, .014), (.018, .132), (0, .132)], root, steel, 24, loc=(x * (W / 2 - .07), -D / 2 + y * (D / 2 - .08), 0), smooth=35)
B_ = D - .030                                             # the body is hollow: two ovens behind the doors
for n, b_, c_ in (("top", (W, B_, .130), (0, -B_ / 2, .675)), ("bottom", (W, B_, .028), (0, -B_ / 2, .144)), ("back", (W, .040, .452), (0, -.020, .384)), ("left", (.018, B_ - .040, .452), (-W / 2 + .009, -B_ / 2 - .020, .384)), ("right", (.018, B_ - .040, .452), (W / 2 - .009, -B_ / 2 - .020, .384)), ("middle", (.030, B_ - .040, .452), (0, -B_ / 2 - .020, .384))): box(f"body_{n}", b_, c_, root, steel, bevel=0)
box("top_tray", (W, D, .030), (0, -D / 2, .755), root, steel, bevel=.004, seg=3)
box("panel", (W, .030, .100), (0, -D + .015, .690), root, steel, bevel=.006, seg=3)
box("deck", (W - .020, D - .020, .012), (0, -D / 2, .776), root, dark, bevel=.002)
box("upstand", (W, .030, .330), (0, -.015, .935), root, steel, bevel=.004, seg=3); box("flue", (W, .110, .026), (0, -.055, 1.113), root, steel, bevel=.005, seg=3)
bm = bmesh.new()
for i in range(22): bm_box(bm, (.036, .062, .0014), (-.525 + i * .050, -.058, 1.1264), bevel=.0005, seg=1)
from_bm("flue_slots", bm, root, black)
CX, CY = (-.390, 0, .390), (-.600, -.260)
for i, x in enumerate(CX):
    for j, y in enumerate(CY):
        n = f"burner_{i + 1}{'ab'[j]}"; lathe(n, [(0, .782), (.085, .782), (.088, .785), (.080, .788), (.056, .789), (.055, .804), (.052, .806), (0, .806)], root, iron, 40, loc=(x, y, 0), smooth=35)
        lathe(n + "_cap", [(0, .8062), (.046, .8062), (.048, .809), (.044, .8135), (0, .8145)], root, brass, 36, loc=(x, y, 0), smooth=45)
        bm = bmesh.new(); S = .172
        for u in (-1, 1): bm_box(bm, (.014, .336, .016), (x + u * S, y, .826), bevel=.003); bm_box(bm, (2 * S, .014, .016), (x, y + u * .161, .826), bevel=.003)
        for q in range(4): t = math.pi / 2 * q; L = S if q % 2 == 0 else .161; b = bmesh.new(); bm_box(b, (L - .030, .013, .016), ((L + .030) / 2, 0, .8265), bevel=.003); b.transform(Matrix.Translation((x, y, 0)) @ Matrix.Rotation(t, 4, "Z")); F.add(bm, b, 0)
        for u in (-1, 1):
            for v in (-1, 1): bm_box(bm, (.016, .016, .038), (x + u * S, y + v * .161, .801), bevel=.002, seg=1)
        from_bm(n + "_grate", bm, root, iron, smooth=30)
for i in range(8):
    x = -.525 + .150 * i; k = empty(f"knob_{i + 1}", root, (x, -D, .692)); lathe(f"knob_{i + 1}_body", [(0, 0), (.027, 0), (.027, -.005), (.021, -.008), (.019, -.030), (.016, -.033), (0, -.0335)], root, black, 32, axis="y", smooth=35, parent=k); box(f"knob_{i + 1}_mark", (.003, .0016, .014), (0, -.0337, .009), root, mark, bevel=0, parent=k)
for s, n in ((-1, "left"), (1, "right")):
    x = s * .297; box(f"oven_{n}_lining", (.560, .003, .448), (x, -.0425, .384), root, dark, bevel=0); box(f"oven_{n}_floor", (.560, B_ - .060, .003), (x, -B_ / 2 - .010, .1600), root, dark, bevel=0)
    bm = bmesh.new()                                        # two wire racks
    for z_ in (.300, .450):
        for u in range(15): bm_tube(bm, [(x - .260 + .5200 * u / 14, -.760, z_), (x - .260 + .5200 * u / 14, -.060, z_)], .0022, 6)
        for w_ in (-.755, -.410, -.065): bm_tube(bm, [(x - .2790, w_, z_ - .004), (x + .2790, w_, z_ - .004)], .0032, 6)
    from_bm(f"oven_{n}_racks", bm, root, steel, smooth=60)
    d = empty(f"oven_{n}_door", root, (x, -D + .026, .165)); box(f"oven_{n}_door_panel", (.560, .034, .440), (0, -.017, .221), root, steel, bevel=.005, seg=3, parent=d)
    prism(f"oven_{n}_window", rounded_rect(.380, .190, .020, 6, (0, .200)), -.0358, -.0335, root, glass, bevel=.0008, parent=d)
    rod(f"oven_{n}_handle", .0115, .480, (0, -.0750, .375), root, steel, 24, bev=.002, axis="x", parent=d)
    for q in (-1, 1): rod(f"oven_{n}_handle_foot_{'ab'[q > 0]}", .0070, .044, (q * .200, -.0540, .375), root, steel, 16, axis="y", parent=d)
box("kick", (W - .080, .012, .060), (0, -D + .110, .100), root, dark, bevel=.002)
finish(a, {"02_burners": dict(direction=(-.4, -1, .9), box=((-.60, -.80, .76), (.10, -.05, .86)), lens=55), "03_knobs": dict(direction=(-.5, -1, .1), box=((-.60, -.85, .40), (.10, -.76, .80)), lens=60)}, hero=(-.6, -1, .45))
