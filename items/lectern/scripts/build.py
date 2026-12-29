"""Speaker's stand in light orange wood: slanted top with a stop for the papers, a gold crest on the front and a bendy microphone. Speakers stand behind it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("lectern")
wood = mat("wood_orange", "#ffffff", .38, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.15, coat=.2)
trim = mat("wood_dark", "#7a4a2c", .4, tex="wood_walnut.jpg", coat=.2)
gold = mat("metal_gold", "#c79a4b", .3, metal=1)
black = mat("plastic_black", "#1a1a1c", .5)
W, D = .60, .44
zt = lambda y: 1.120 - (y + D / 2) * .30                    # underside of the top: high at the front, low towards the speaker
F = .070
T = .020
box("plinth", (W + .040, D + .040, F), (0, 0, F / 2), root, trim, bevel=.005, grain="x")
for sx, s in ((-1, "left"), (1, "right")):
    prism(f"side_{s}", [(-D / 2 + T, F + .0003), (D / 2, F + .0003), (D / 2, zt(D / 2)), (-D / 2 + T, zt(-D / 2 + T))], sx * (W / 2) - (T if sx > 0 else 0), sx * (W / 2) + (T if sx < 0 else 0), root, wood, plane="yz", bevel=.0015, uv=1, grain="z")
prism("front", [(-D / 2, F + .0003), (-D / 2 + T - .0003, F + .0003), (-D / 2 + T - .0003, zt(-D / 2 + T)), (-D / 2, zt(-D / 2))], -W / 2, W / 2, root, wood, plane="yz", bevel=.0015, uv=1, grain="z")
for i, z in enumerate((.42, .80)): box(f"shelf_{i+1}", (W - 2 * T - .0006, D - T - .050, .018), (0, .005, z), root, wood, bevel=.001, grain="x")
box("foot_board", (W - 2 * T - .0006, D - T - .002, .014), (0, T / 2, F + .0075), root, wood, bevel=0, grain="x")
# raised frame on the front
for z, s in ((.150, "bottom"), (1.030, "top")): box(f"moulding_{s}", (W - .080, .010, .022), (0, -D / 2 - .0048, z), root, trim, bevel=.003, grain="x")
for sx, s in ((-1, "left"), (1, "right")): box(f"moulding_{s}", (.022, .010, .8576), (sx * (W / 2 - .0510), -D / 2 - .0048, .590), root, trim, bevel=.003, grain="z")
# crest: a plain scalloped shield, no hotel's mark
def crest(s):
    o = []
    for i in range(96):
        t = 2 * math.pi * i / 96; o.append(((.082 + .0065 * abs(math.sin(4 * t))) * s * math.cos(t), .700 + (.098 + .0065 * abs(math.sin(4 * t))) * s * math.sin(t)))
    return o
prism("crest", crest(1), -D / 2 - .0090, -D / 2 + .0003, root, gold, plane="xz", bevel=.0018)
prism("crest_field", crest(.80), -D / 2 - .0110, -D / 2 - .0087, root, trim, plane="xz", bevel=.0006)
prism("crest_star", [((.045 if i % 2 == 0 else .019) * math.sin(math.pi * i / 8), .700 + (.045 if i % 2 == 0 else .019) * math.cos(math.pi * i / 8)) for i in range(16)], -D / 2 - .0135, -D / 2 - .0108, root, gold, plane="xz", bevel=.0005)
# slanted top
al = math.atan(.30); top = empty("top", root, (0, 0, zt(0))); top.rotation_euler = (-al, 0, 0)
L = (D + .060) / math.cos(al)
box("top_board", (W + .140, L, .024), (0, 0, .0122), root, wood, bevel=.004, grain="x", parent=top)
box("paper_stop", (W + .100, .014, .022), (0, L / 2 - .012, .0350), root, trim, bevel=.003, grain="x", parent=top)
# shaped board along the front edge: two peaks with a dip between them
h_ = [(.340, .022), (.200, .024), (.130, .034), (.095, .062), (.065, .080), (.040, .066), (.020, .042), (0, .036)]
h_ = [(p.x, p.z) for p in smooth_path([Vector((x, 0, z)) for x, z in h_], 5)]; zc = zt(-.238) + .020
prism("top_crest", [(-.340, zc), (.340, zc)] + [(x, zc + z) for x, z in h_] + [(-x, zc + z) for x, z in h_[-2::-1]], -.247, -.229, root, wood, plane="xz", bevel=.002, grain="x")
# microphone on a bendy neck
b = Vector((-.20, -.19, 0)); tz = lambda y: zt(0) - math.sin(al) * y + 0
bz = zt(-.19) + .0252
lathe("microphone_base", [(0, 0), (.026, 0), (.026, .008), (.022, .014), (.008, .018), (0, .018)], root, black, 32, loc=(-.20, -.19, bz), rot=(-al, 0, 0))
P = smooth_path([Vector((-.20, -.188, bz + .012)), Vector((-.20, -.182, bz + .08)), Vector((-.198, -.150, bz + .20)), Vector((-.185, -.060, bz + .285)), Vector((-.170, .030, bz + .300))], 8)
tube("microphone_neck", P, .0040, root, black, 12)
d = (P[-1] - P[-2]).normalized()
lathe("microphone", [(0, -.004), (.0065, -.004), (.0068, .030), (.0125, .034), (.0135, .050), (.0120, .066), (.006, .0735), (0, .075)], root, black, 24, loc=P[-1], rot=d.to_track_quat("Z", "Y").to_euler())
finish(a, {
    "02_closeup_crest": dict(direction=(-.4, -1, .15), box=((-.14, -.25, .56), (.14, -.2, .84)), lens=70),
    "03_speakers_side": dict(direction=(-.5, 1, .55), box=((-.33, -.25, .35), (.33, .25, 1.45)), lens=55),
}, hero=(-.6, -1, .28))
