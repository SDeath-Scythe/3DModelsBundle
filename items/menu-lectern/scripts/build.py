"""A slim black stand that holds the menu by the entrance, with a small lamp bent over the sheet."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("menu-lectern")
from lettering import letters
m = black(); ink = mat("ink_dark", "#3a2a22", .8)
prism("foot", rounded_rect(.42, .32, .03, 6), 0, .014, root, m, plane="xy", bevel=.003)
prism("post", rounded_rect(.050, .030, .004, 3, (0, .04)), .0142, 1.000, root, m, plane="xy")
for v in bpy.data.objects["post"].data.vertices:                                          # the top is cut at the slope of the board
    if v.co.z > .9: v.co.z = 1.0344 + (v.co.y - .0247) * 1.428
b = empty("board", root, (0, .010, 1.045)); b.rotation_euler = (math.radians(-35), 0, 0)
prism("tray", rounded_rect(.380, .500, .012, 4), .0040, .0180, root, m, bevel=.002, parent=b); prism("rim", rounded_rect(.380, .500, .012, 4), -.0100, .0038, root, m, bevel=.002, parent=b)
box("sheet", (.340, .0016, .460), (0, -.0110, 0), root, mat("paper_cream", "#f6f1e6", .8), bevel=0, parent=b)
letters("words_title", "MENU", .050, root, ink, (0, -.0126, .175), font=FONT, res=6, parent=b)
rnd = random.Random(2); W_ = ("Breakfast", "Turkish eggs", "French toast", "Eggs Benedict", "All day", "Corn ribs", "Creamy pasta", "Loaded fries", "Drinks", "Latte", "Orange juice")
for i, t in enumerate(W_):
    h = t in ("Breakfast", "All day", "Drinks"); letters(f"words_{i+1:02d}", t, .026 if h else .021, root, ink, (0, -.0126, .122 - i * .0300), font=FONT, res=3, parent=b)
box("ledge", (.380, .026, .010), (0, -.0232, -.244), root, m, bevel=.002, parent=b)
tube("lamp_arm", smooth_path([(0, .0110, .2400), (0, .0110, .300), (0, -.010, .335), (0, -.060, .345), (0, -.100, .335)], 6), .006, root, m, 12, parent=b)
rod("lamp_head", .014, .240, (0, -.108, .330), root, m, 20, .003, axis="x", parent=b); box("lamp_light", (.220, .010, .004), (0, -.1060, .3155), root, glow(), bevel=.001, parent=b)
finish(a, {"02_closeup_sheet": dict(direction=(-.2, -1, .8), box=((-.19, -.2, .85), (.19, .2, 1.3)), lens=65),
           "03_closeup_lamp": dict(direction=(-.8, -1, .2), box=((-.15, -.1, 1.15), (.15, .25, 1.4)), lens=65)}, hero=(-.6, -1, .45))
