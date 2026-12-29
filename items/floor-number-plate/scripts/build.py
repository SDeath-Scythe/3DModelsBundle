"""Big plate for the wall between the lifts, with the word FLOOR and an empty field for the number. Put the digits model on it at three times its size. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("floor-number-plate")
dark = mat("plate_dark", "#22262b", .38, coat=.3)
brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
W, H = .300, .380
prism("back_box", rounded_rect(W - .020, H - .020, .010, 5), -.0100, 0, root, dark)
prism("plate", rounded_rect(W, H, .014, 8), -.0180, -.0102, root, dark, bevel=.002, seg=3)
box("line", (.200, .0016, .0030), (0, -.0190, -.098), root, brass, bevel=.0004)
letters("word_floor", "FLOOR", .036, root, brass, (0, -.0190, -.136), spacing=1.25, res=8)
for x in (-1, 1):
    for z in (-1, 1): cyl(f"pin_{'left' if x < 0 else 'right'}_{'low' if z < 0 else 'high'}", .0055, .0030, (x * (W / 2 - .020), -.0195, z * (H / 2 - .020)), root, brass, 24, bev=.0008, axis="y")
finish(a, {
    "02_closeup_word": dict(direction=(-.5, -1, .3), box=((-.12, -.02, -.17), (.12, 0, -.08)), lens=80),
    "03_side": dict(direction=(-1, -.4, .2), box=((-.15, -.02, -.19), (.15, 0, .19)), lens=80),
}, hero=(-.5, -1, .2))
