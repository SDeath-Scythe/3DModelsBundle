"""Board beside the lifts that says what is on each floor. A dark board in a brass frame with cream lettering. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters, one
a = args()
root = start("lift-directory")
dark = mat("plate_dark", "#22262b", .38, coat=.3)
brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
cream = mat("paint_cream", "#f2ead8", .5)
W, H = .460, .640
prism("back_box", rounded_rect(W - .024, H - .024, .008, 5), -.0120, 0, root, dark)
prism("board", rounded_rect(W - .020, H - .020, .006, 6), -.0200, -.0122, root, dark, bevel=.001)
prof = lambda g, y: [Vector((x, y, z)) for x, z in rounded_rect(W - 2 * g, H - 2 * g, max(.012 - g, .002), 6)]
loft("frame", [prof(0, -.0100), prof(0, -.0230), prof(.002, -.0250), prof(.012, -.0250), prof(.014, -.0230), prof(.014, -.0195)], root, brass, closed=True, smooth=35)
def left(name, text, size, m, x, z, **k):              # lettering that starts at x
    o = letters(name, text, size, root, m, (0, 0, 0), res=5, **k)
    if text == "1": one(o)
    o.location = (x - min(v.co.x for v in o.data.vertices), -.0210, z)
left("title", "HOTEL FLOORS", .030, brass, -.180, .236, spacing=1.2)
box("line_top", (.360, .0012, .0022), (0, -.0206, .200), root, brass, bevel=0)
rows = (("9", "Spa and play", "Hammam, sauna, massage, playroom, terrace"), ("2 - 8", "Bedrooms", "Rooms 201 to 806"), ("1", "Events and leisure", "Event hall, meeting room, gym, billiards, library, toilets"), ("G", "Reception", "Restaurant, lounge, toilets"))
for i, (n, t, s) in enumerate(rows):
    z = .128 - i * .118
    left(f"floor_{i+1}", n, .046, brass, -.180, z)
    left(f"name_{i+1}", t, .028, cream, -.060, z + .014)
    left(f"places_{i+1}", s.split(", ", 2)[0] + (", " + s.split(", ", 2)[1] if ", " in s else "") + ("," if s.count(", ") > 1 else ""), .0190, cream, -.060, z - .022)
    if s.count(", ") > 1: left(f"places_{i+1}b", s.split(", ", 2)[2], .0190, cream, -.060, z - .0445)
    if i < 3: box(f"line_{i+1}", (.360, .0012, .0012), (0, -.0206, z - .064), root, brass, bevel=0)
finish(a, {
    "02_closeup_lines": dict(direction=(-.4, -1, .2), box=((-.20, -.02, .02), (.06, 0, .20)), lens=80),
    "03_side": dict(direction=(-1, -.4, .2), box=((-.23, -.02, -.32), (.23, 0, .32)), lens=80),
}, hero=(-.45, -1, .15))
