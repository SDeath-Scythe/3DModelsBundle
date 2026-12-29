"""Red fire extinguisher on a wall bracket, with a hose, a gauge and a pin. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("fire-extinguisher")
red = mat("paint_red", "#c0161c", .25, coat=.6)
black = mat("plastic_black", "#1a1a1c", .5)
chrome = mat("metal_chrome", "#dfe1e3", .15, metal=1)
steel = mat("metal_silver", "#c9ccd0", .35, metal=1)
white = mat("label_white", "#f4f3ee", .5)
blue = mat("label_blue", "#1f4fa3", .5)
green = mat("gauge_green", "#3aa655", .5)
yellow = mat("pin_yellow", "#f0c22b", .5)
R, Y = .080, -.112
C = dict(loc=(0, Y, 0))
lathe("cylinder", [(0, .0120), (.055, .0120), (.066, .0060), (.074, .0100), (R, .030), (R, .400), *[(.030 + (R - .030) * math.cos(t), .400 + .078 * math.sin(t)) for t in (math.pi / 20 * i for i in range(1, 11))], (.022, .480), (.022, .490), (0, .490)], root, red, 64, **C)
lathe("base_ring", [(.050, .0004), (.076, .0004), (.0815, .010), (.0815, .040), (.0803, .042), (.0803, .030), (.074, .0098), (.050, .0098), (.050, .0004)], root, black, 48, **C)
def wrap(name, z0, z1, a0, a1, r, m, n=20):
    A = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    return loft(name, [[Vector((q * math.sin(t), Y - q * math.cos(t), z)) for q, z in ((r - .0015, z0), (r, z0), (r, z1), (r - .0015, z1))] for t in A], root, m, smooth=40)
wrap("label", .150, .350, -62, 62, R + .0010, white)
wrap("label_band", .312, .342, -61, 61, R + .0020, blue)
for i in range(4): wrap(f"label_line_{i+1}", .286 - i * .012, .290 - i * .012, -52, -8 - i * 6, R + .0020, blue, 10)
for i in range(3): wrap(f"label_picture_{i+1}", .170, .215, -52 + i * 38, -26 + i * 38, R + .0020, red if i == 1 else blue, 8)
# valve, gauge, handles
lathe("valve", [(0, .4895), (.021, .4895), (.021, .502), (.015, .506), (.015, .546), (0, .546)], root, steel, 32, **C)
cyl("valve_body", .011, .060, (-.030, Y, .522), root, steel, 24, axis="x")
R_ = dict(loc=(.0290, Y, .522), rot=(0, math.radians(90), 0))
lathe("gauge", [(0, 0), (.017, 0), (.0185, .003), (.0185, .013), (.0170, .015), (.0155, .015), (.0155, .0125), (0, .0125)], root, black, 32, **R_)
lathe("gauge_face", [(0, .0126), (.0153, .0126), (.0153, .0132), (0, .0132)], root, white, 32, **R_)
prism("gauge_green", [(Y + r * math.cos(t), .522 + r * math.sin(t)) for r, A in ((.0140, range(40, 141, 10)), (.0095, range(140, 39, -10))) for t in [math.radians(q) for q in A]], .0290 + .0131, .0290 + .0140, root, green, plane="yz")
box("gauge_needle", (.0005, .0014, .0125), (.0290 + .0146, Y, .5285), root, black, bevel=0)
def lever(name, z0, z1, drop):
    p = smooth_path([Vector((0, Y + .022, z0)), Vector((0, Y - .010, z0 + .002)), Vector((0, Y - .060, z1)), Vector((0, Y - .118, z1 - drop))], 6)
    rg = []
    for q in p: rg.append([q + Vector((x, 0, z)) for x, z in ((-.012, -.004), (-.010, -.0055), (-.0085, 0), (.0085, 0), (.010, -.0055), (.012, -.004), (.012, .002), (-.012, .002))][::-1])
    loft(name, rg, root, black, smooth=40)
lever("carry_handle", .5475, .553, .014); lever("squeeze_handle", .578, .592, .006)
box("handle_link", (.0140, .034, .034), (0, Y + .005, .5630), root, steel, bevel=.002)
cyl("handle_pin", .004, .030, (-.015, Y + .012, .572), root, chrome, 14, axis="x")
cyl("safety_pin", .0022, .044, (-.026, Y - .006, .566), root, chrome, 12, axis="x")
tube("safety_ring", [(-.040 + .014 * math.cos(t), Y - .006, .566 + .014 * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(24)]], .0016, root, chrome, 8, closed=True)
box("seal_tag", (.0012, .014, .024), (.0185, Y - .006, .5520), root, yellow, bevel=0)
# hose down the left side into its clip
h = smooth_path([Vector((-.030, Y, .522)), Vector((-.060, Y, .520)), Vector((-.094, Y - .006, .490)), Vector((-.101, Y - .008, .420)), Vector((-.0945, Y - .008, .30)), Vector((-.0945, Y - .008, .20))], 8)
tube("hose", h, .0085, root, black, 16)
lathe("nozzle", [(0, 0), (.0100, 0), (.0100, .040), (.0125, .046), (.0140, .115), (.0125, .115), (.0100, .050), (0, .050)], root, black, 28, loc=(-.0945, Y - .008, .205), rot=(math.pi, 0, 0))
tube("hose_clip", [Vector((-.0785, Y - .008 + .0, .240)), Vector((-.0880, Y - .008, .240))], .0050, root, black, 12)
tube("hose_clip_ring", [(-.0945 + .0098 * math.cos(t), Y - .008 + .0098 * math.sin(t), .240) for t in [2 * math.pi * i / 20 for i in range(20)]], .0018, root, black, 8, closed=True)
# bracket: plate on the wall and a band round the cylinder
box("bracket_plate", (.050, .0030, .300), (0, -.0018, .300), root, steel, bevel=.0008)
for i, z in enumerate((.190, .400)): box(f"bracket_arm_{i+1}", (.036, abs(Y) - R - .0024, .030), (0, -.0032 - (abs(Y) - R - .0024) / 2, z), root, steel, bevel=.001)
tube("band", [((R + .0016) * math.cos(t), Y + (R + .0016) * math.sin(t), .400) for t in [2 * math.pi * i / 48 for i in range(48)]], .0016, root, chrome, 8, closed=True)
for i, z in enumerate((.300, .435)): cyl(f"screw_{i+1}", .0045, .0025, (0, -.0056, z), root, chrome, 16, axis="y")
finish(a, {
    "02_closeup_handle": dict(direction=(-.7, -1, .4), box=((-.11, -.24, .46), (.05, -.05, .61)), lens=70),
    "03_label": dict(direction=(-.3, -1, .1), box=((-.09, -.2, .14), (.09, -.1, .36)), lens=70),
}, hero=(-.6, -1, .3))
