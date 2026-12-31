"""Card payment machine on a slanted stand: a small lit screen, rubber keys and a slot for the card. Front -Y, no bank or card brand on it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from artframes import picture

a = args(); root = start("card-reader")
dark = mat("plastic_dark", "#2a2d30", .45); grey = mat("rubber_keys", "#c9ccce", .6); scr = mat("screen_pay", "#ffffff", .15, tex="screen_pay.jpg", emit="#ffffff", estr=0, coat=.5); black = mat("plastic_black", "#121212", .3)
red = mat("key_red", "#b5453a", .5); yel = mat("key_yellow", "#d9a441", .5); grn = mat("key_green", "#4f9a62", .5); alu = mat("metal_light", "#b9bcbf", .32, metal=1); led = mat("light_on", "#7fd08c", .3, emit="#6fe08a", estr=2)
W, L, T, UP = .076, .158, .022, 32
h = empty("machine", root, (0, -.036, .034)); h.rotation_euler.x = math.radians(UP)
P = dict(parent=h)
rings = [[Vector((x, y, z)) for x, y in rounded_rect(W - 2 * g, L - 2 * g, .012, 6, (0, L / 2 - .010))] for z, g in ((0, .004), (.003, .001), (T - .004, 0), (T - .001, .0015), (T, .0040))]
loft("body", rings, root, dark, smooth=45, **P)
prism("screen_glass", rounded_rect(W - .010, .062, .004, 5, (0, .108)), T - .0006, T + .0008, root, black, plane="xy", bevel=.0003, **P)
s = picture("screen", W - .018, .052, 0, root, scr); s.parent = h; s.location = (0, .082, T + .0011); s.rotation_euler = (-math.pi / 2, 0, 0)
for r in range(4):
    for c in range(3): prism(f"key_{r}{c}", rounded_rect(.0165, .0095, .003, 4, (-.0215 + .0215 * c, .060 - .0135 * r)), T - .0008, T + .0016, root, grey if r < 3 or c == 1 else (red, None, yel)[c], plane="xy", bevel=.0005, **P)
prism("key_enter", rounded_rect(.058, .0080, .003, 4, (0, .0055)), T - .0008, T + .0016, root, grn, plane="xy", bevel=.0005, **P)
for i in range(4): prism(f"light_{i + 1}", rounded_rect(.0070, .0022, .001, 3, (-.018 + .012 * i, .1435)), T - .0006, T + .0007, root, led if i == 0 else grey, plane="xy", **P)
box("slot", (.058, .0030, .0040), (0, -.0085, .008), root, black, bevel=.0004, **P)
box("foot", (.090, .130, .006), (0, .020, .003), root, alu, bevel=.002, seg=3)
sec = lambda y, z, w, t: [Vector((x, y + v, z)) for x, v in rounded_rect(w, t, .006, 4)]
loft("post", [sec(.034, .0058, .046, .030), sec(.034, .030, .040, .024), [Vector((x, .033 + v, .0785 + .625 * v)) for x, v in rounded_rect(.038, .022, .006, 4)]], root, alu, smooth=45)
tube("cable", [(p[0], p[1], max(p[2], .0025)) for p in smooth_path([(0, .046, .040), (.004, .070, .030), (.010, .092, .0030), (.040, .110, .0030)], 7)], .0024, root, black, 8)
finish(a, {"02_the_screen": dict(direction=(-.2, -.8, .9), box=((-.045, -.05, .03), (.045, .09, .13)), lens=70)}, hero=(-.5, -1, .6))
