"""Switch by the bedroom door that turns the power on when a key card stands in it, with a card in the slot and a small green light. The back is on y = 0, the middle on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args(); root = start("key-card-switch")
brass = mat("metal_brass_brushed", "#c4a36a", .34, metal=1); white = mat("switch_white", "#f2f0ea", .35); black = mat("plastic_black", "#1f1f21", .5); card = mat("card_cream", "#f1ead9", .35); accent = mat("card_teal", "#1f5a5a", .35); green = mat("light_on", "#7fd08c", .3, emit="#6fe08a", estr=2); ink = mat("ink", "#5a5348", .7)
prism("plate", rounded_rect(.086, .086, .007, 6), -.0085, 0, root, brass, bevel=.0016, seg=3)
prism("pocket_back", rounded_rect(.066, .066, .004, 5), -.0130, -.0083, root, white, bevel=.0010); prism("pocket_front", [(-.033, -.033), (.033, -.033), (.033, .012), (.016, .012), (.010, .003), (-.010, .003), (-.016, .012), (-.033, .012)], -.0205, -.0158, root, white, bevel=.0012, seg=3)
for s in (-1, 1): box(f"pocket_side_{'lr'[s > 0]}", (.0050, .0075, .044), (s * .0297, -.01225, -.0103), root, white, bevel=.0010)
box("pocket_floor", (.0600, .0075, .005), (0, -.01225, -.0298), root, white, bevel=.0010)
c = empty("card", root, (0, -.0144, 0)); prism("card_body", rounded_rect(.0540, .0856, .0032, 6, (0, .0148)), -.0004, .0004, root, card, bevel=.0001, parent=c); prism("card_band", rounded_rect(.0540, .0120, .0002, 1, (0, .0420)), -.00055, -.0004, root, accent, bevel=0, parent=c)
cyl("light", .0020, -.0008, (0, -.0204, -.0220), root, green, 20, axis="y")
bm = bmesh.new()                                            # a small drawing of a card
for x, z, w_, h_ in ((0, -.0060, .0120, .0007), (0, -.0150, .0120, .0007), (-.0057, -.0105, .0007, .0090), (.0057, -.0105, .0007, .0090), (0, -.0085, .0120, .0015)): bm_box(bm, (w_, .0002, h_), (x, -.02055, z))
from_bm("card_mark", bm, root, ink)
finish(a, {"02_card": dict(direction=(-.6, -1, .4), box=((-.045, -.022, -.045), (.045, 0, .06)), lens=80)}, hero=(-.5, -1, .25))
