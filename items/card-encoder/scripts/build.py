"""Small machine that writes a key card: a dark wedge with a slot, a card halfway in and a green light. Front -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from artframes import picture

a = args(); root = start("card-encoder")
dark = mat("plastic_dark", "#2a2d30", .5); grey = mat("plastic_grey", "#5a6066", .45); slot = mat("slot_black", "#0a0a0a", .8); led = mat("light_on", "#7fd08c", .3, emit="#6fe08a", estr=2); card = mat("card_white", "#f2efe8", .35, coat=.3); band = mat("card_band", "#2c4a68", .4); rub = mat("rubber", "#1b1b1b", .8)
W, D = .118, .150
rings = [[Vector((x, y, z)) for x, y in rounded_rect(W - 2 * g, D - 2 * g, .014 - g * .6, 6)] for z, g in ((.003, .002), (.006, 0), (.030, .001), (.038, .004), (.0405, .010))]
loft("body", rings, root, dark, smooth=45)
prism("plate", rounded_rect(.082, .072, .006, 5, (0, .022)), .0400, .0416, root, grey, plane="xy", bevel=.0004)
box("slot", (.092, .004, .0060), (0, -D / 2 + .0012, .022), root, slot, bevel=.0005); box("lip", (.100, .0050, .0040), (0, -D / 2 - .0006, .0165), root, grey, bevel=.0010)
for i in range(3): prism(f"light_{i + 1}", rounded_rect(.012, .0035, .0015, 4, (-.022 + .022 * i, -.034)), .0398, .0412, root, led if i == 0 else grey, plane="xy", bevel=.0003)
c = empty("card", root, (0, -D / 2 - .010, .0216)); 
prism("card_plastic", rounded_rect(.0540, .0856, .0030, 5, (0, .0128)), 0, .0009, root, card, plane="xy", bevel=.0002, parent=c); prism("card_band", [(-.026, -.020), (.026, -.020), (.026, -.011), (-.026, -.011)], .00085, .00105, root, band, plane="xy", parent=c)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): cyl(f"foot_{i + 1}", .006, .0036, (x * .042, y * .058, 0), root, rub, 14)
tube("cable", smooth_path([(0, D / 2 - .004, .014), (.002, D / 2 + .020, .010), (.018, D / 2 + .046, .0026), (.060, D / 2 + .060, .0026)], 7), .0022, root, rub, 8)
finish(a, {"02_the_slot": dict(direction=(-.35, -1, .45), box=((-.06, -.12, 0), (.06, -.05, .045)), lens=70)}, hero=(-.5, -1, .6))
