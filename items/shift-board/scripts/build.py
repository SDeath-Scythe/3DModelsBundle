"""A white board with the week's work plan in colored cards and a tray of pens. 1.2 m wide, 0.8 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("shift-board")
al, wh, bk = alu(), mat("board_white", "#fafaf7", .18, coat=.6), steel("black"); W, H = 1.20, .80; box("board", (W - .020, .012, H - .020), (0, -.0066, 0), root, wh, bevel=0); holed("frame", rr(W, H, .012, n=4), [rr(W - .036, H - .036, .004, n=3)], -.022, -.0130, root, al, bevel=.002)
Y = -.0127; days = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"); rows = ("Desk", "Rooms", "Kitchen", "Night"); x0, x1, z0, z1 = -.54, .54, -.33, .26; cx = (x1 - x0 - .16) / 7; cz = (z1 - z0 - .07) / 4; L = bmesh.new()
for i in range(8): x = x0 + .16 + cx * i; bm_box(L, (.0024, .0006, z1 - z0), (x, Y - .0004, (z0 + z1) / 2))
for j in range(5): z = z0 + cz * j; bm_box(L, (x1 - x0, .0006, .0024), (0, Y - .0012, z))
from_bm("lines", L, root, bk); text("THIS WEEK", .050, "title", root, bk, (x0, Y - .0006, .325), depth=.0008, align="LEFT")
for i, d in enumerate(days): text(d, .024, f"day_{i+1}", root, bk, (x0 + .16 + cx * (i + .5), Y - .0006, z1 - .035), depth=.0008)
r = random.Random(8); cs = ("#8fc3a6", "#f2cf4a", "#e79a86", "#8fb6d6"); M = [mat(f"card_{k+1}", c, .8) for k, c in enumerate(cs)]; B = [bmesh.new() for _ in cs]; W_ = bmesh.new()
for j, t in enumerate(rows):
    z = z1 - .07 - cz * (j + .5); text(t, .024, f"row_{j+1}", root, bk, (x0 + .008, Y - .0006, z), depth=.0008, align="LEFT")
    for i in range(7):
        for k in range(2):
            if r.random() < .78: x = x0 + .16 + cx * (i + .5); zz = z + (.5 - k) * cz * .44; q = r.randrange(4); bm_box(B[q], (cx - .024, .0014, cz * .36), (x, Y - .0030, zz)); bm_box(W_, (cx * r.uniform(.35, .60), .0006, .0036), (x - .008, Y - .0044, zz))
for k, b in enumerate(B): from_bm(f"cards_{k+1}", b, root, M[k])
from_bm("card_words", W_, root, bk); box("tray", (.50, .0560, .006), (.18, -.0410, -H / 2 - .0040), root, al, bevel=.0015); box("tray_lip", (.50, .004, .014), (.18, -.0670, .0062 - H / 2), root, al, bevel=.0010)
for i, c in enumerate(("#c4473a", "#2f5fa8", "#1e2023")): rod(f"pen_{i+1}", .0075, .115, (.05 + .135 * i, -.0440, -H / 2 + .0068), root, mat(f"pen_{i+1}", c, .4, coat=.3), 18, bev=.002, axis="x")
finish(a, {"02_cards": dict(direction=(-.25, -1, .1), box=((-.55, -.03, -.1), (.1, 0, .36)), lens=75)}, hero=(-.4, -1, .15))
