"""Walnut tray with two stacks of key cards in paper sleeves and one card lying in front. A card can be taken out. Front -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from artframes import picture

a = args(); root = start("key-card-tray")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3); felt = mat("felt_dark", "#2d3338", .95); card = mat("card_white", "#f2efe8", .35, coat=.3); band = mat("card_band", "#2c4a68", .4); gold = mat("brass_brushed", "#c8a45c", .3, metal=1); sleeve = mat("paper_sleeve", "#d9c9ae", .8)
W, D, H, T = .230, .130, .034, .008
box("bottom", (W - 2 * T + .002, D - 2 * T + .002, .006), (0, 0, .003), root, wood, bevel=0, grain="x")
box("felt", (W - 2 * T - .001, D - 2 * T - .001, .0014), (0, 0, .0067), root, felt, bevel=.0003)
for s, n in ((-1, "front"), (1, "back")): box(f"side_{n}", (W, T, H), (0, s * (D / 2 - T / 2), H / 2), root, wood, bevel=.0016, seg=3, grain="x")
for s, n in ((-1, "left"), (1, "right")): box(f"side_{n}", (T, D - 2 * T - .0002, H - .004), (s * (W / 2 - T / 2), 0, (H - .004) / 2), root, wood, bevel=.0014, grain="y")
box("divider", (.005, D - 2 * T - .0004, H - .012), (.006, 0, .0072 + (H - .012) / 2), root, wood, bevel=.0010, grain="y")
CW_, CH = .0856, .0540
def one(name, x, y, z, rot, parent=None):
    """A card flat on z, with a dark band, a small gold mark and a slit of white. Its own node, so that it can be lifted."""
    n = empty(name, root, (x, y, z), parent); n.rotation_euler.z = math.radians(rot)
    c = prism(name + "_plastic", rounded_rect(CW_, CH, .0032, 5), 0, .0009, root, card, plane="xy", bevel=.0002, parent=n); b = prism(name + "_band", [(-CW_ / 2 + .001, -.016), (CW_ / 2 - .001, -.016), (CW_ / 2 - .001, -.006), (-CW_ / 2 + .001, -.006)], .00085, .00105, root, band, plane="xy", parent=n)
    m = prism(name + "_mark", rounded_rect(.012, .009, .0022, 4, (-.027, .010)), .00085, .00110, root, gold, plane="xy", parent=n); return n
import random; r = random.Random(2)
for k in range(14): one(f"card_l{k + 1}", -.0545 + r.uniform(-.0008, .0008), .004 + r.uniform(-.0008, .0008), .0078 + k * .00125, r.uniform(-.8, .8))
bm = bmesh.new()
for k in range(9): bm_box(bm, (.094, .064, .0014), (.0595 + r.uniform(-.0012, .0012), .006 + r.uniform(-.0012, .0012), .0084 + k * .0018), bevel=.0004, seg=1)
from_bm("sleeves", bm, root, sleeve, smooth=30)
one("card_in_sleeve", .0595, -.018, .0243, 0)
one("card_out", -.02, -.105, .0002, 9)
finish(a, {"02_the_cards": dict(direction=(-.35, -.8, .9), box=((-.11, -.07, .0), (.11, .06, .04)), lens=70)}, hero=(-.4, -.9, .75))
