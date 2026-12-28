"""Window for the window wall: grey aluminium frame, a fixed pane and a sliding pane. Room side faces the front.
Origin at the bottom middle of the opening. The sliding pane is the pivot "sash_sliding"."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, D = 1.796, 1.676, .086          # fits the 1.80 x 1.70 opening above the 20 mm sill
F = .046                              # frame bar
S = .050                              # sash bar

a = args()
root = start("window")
alu = mat("metal_window_frame", "#8f9294", .42, metal=.85)
glass = mat("glass_window", "#cfe0e4", .04, alpha=.22)
seal = mat("rubber_seal", "#1f1f20", .7)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)

box("frame_bottom", (W, D, F), (0, 0, F / 2), root, alu, bevel=.002)
box("frame_top", (W, D, F), (0, 0, H - F / 2), root, alu, bevel=.002)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"frame_{s}", (F, D, H - 2 * F - .0006), (sx * (W / 2 - F / 2), 0, H / 2), root, alu, bevel=.002)
for y in (-.030, .0, .030):           # track ribs the panes run in
    for z, n in ((F + .004, "bottom"), (H - F - .004, "top")):
        box(f"track_{n}_{int((y + .03) * 1000 / 30) + 1}", (W - 2 * F - .001, .004, .0076), (0, y, z), root, alu, bevel=.0008)

SW = (W - 2 * F) / 2 + S / 2 - .002
SH = H - 2 * F - .018
def sash(n, cx, y):
    p = empty(f"sash_{n}", root, (cx, y, F + .009))
    for z, k in ((S / 2, "bottom"), (SH - S / 2, "top")):
        box(f"sash_{n}_{k}", (SW, .022, S), (0, 0, z), root, alu, bevel=.002, parent=p)
    for sx, k in ((-1, "left"), (1, "right")):
        box(f"sash_{n}_{k}", (S, .022, SH - 2 * S - .0006), (sx * (SW / 2 - S / 2), 0, SH / 2), root, alu, bevel=.002, parent=p)
    gw, gh = SW - 2 * S, SH - 2 * S
    box(f"sash_{n}_glass", (gw - .001, .006, gh - .001), (0, 0, SH / 2), root, glass, bevel=0, parent=p)
    for y2, k in ((-.0052, "in"), (.0052, "out")):
        bm = bmesh.new()
        for sx in (-1, 1):
            bm_box(bm, (.004, .004, gh - .001), (sx * (gw / 2 - .0026), 0, SH / 2))
        for sz in (-1, 1):
            bm_box(bm, (gw - .0096, .004, .004), (0, 0, SH / 2 + sz * (gh / 2 - .0026)))
        from_bm(f"sash_{n}_seal_{k}", bm, root, seal, loc=(0, y2, 0), parent=p)
    return p
off = (W - 2 * F) / 2 - SW / 2 - .001
sash("fixed", off, .0155)
sl = sash("sliding", -off, -.0155)
# pull and crescent lock on the sliding pane
prism("pull_plate", rounded_rect(.022, .150, .006, 5), -.0145, -.0112, root, steel, bevel=.001, loc=(-SW / 2 + S / 2, 0, SH / 2), smooth=40, parent=sl)
prism("pull_grip", rounded_rect(.007, .110, .003, 4), -.030, -.0147, root, steel, bevel=.0015, loc=(-SW / 2 + S / 2 + .004, 0, SH / 2), smooth=40, parent=sl)
prism("lock_body", rounded_rect(.018, .054, .005, 5), -.0200, -.0112, root, steel, bevel=.002, loc=(SW / 2 - S / 2, 0, SH / 2), smooth=40, parent=sl)
prism("lock_lever", rounded_rect(.009, .040, .004, 5, c=(0, .012)), -.0260, -.0203, root, steel, bevel=.0015, loc=(SW / 2 - S / 2, 0, SH / 2), smooth=40, parent=sl)

finish(a, {
    "02_closeup_meeting_bars": dict(direction=(-.5, -1, .25), box=((-.12, -.05, .65), (.18, 0, 1.0)), lens=75),
    "03_corner": dict(direction=(.6, -1, .5), box=((-.92, -.05, 0), (-.55, .05, .25)), lens=70),
}, hero=(-.5, -1, .2))
