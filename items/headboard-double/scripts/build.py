"""Wall headboard for a double bed: walnut panels divided by aluminium strips, solid end frames, two sockets.
The back is on the wall line (y = 0) and the bed stands in front of it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H = 3.00, 1.16                      # whole headboard
END_W, END_D = .055, .075              # solid frames at both ends
T = .032                               # panel thickness
STRIP = .012                           # aluminium strip width
RAIL_Z = .74                           # height of the long horizontal strip
COLS = (-.96, -.32, .32, .96)          # vertical strips
SOCKET_X, SOCKET_Z = 1.20, .64

a = args()
root = start("headboard-double")
walnut = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
frame = mat("wood_walnut_frame", "#c9b6a6", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
alu = mat("metal_aluminium", "#c9cacb", .28, metal=1)
white = mat("plastic_white", "#f0efec", .35)
dark = mat("plastic_dark", "#2a2826", .6)

# backing board that carries the panels, set in from the front so the strips sit in a real groove
IN = W / 2 - END_W
box("backing", (2 * IN - .002, .012, H - .03), (0, -.0065, H / 2 - .008), root, frame, bevel=.001)
xs = [-IN] + list(COLS) + [IN]
rows = ((.045, RAIL_Z - STRIP / 2, "lower"), (RAIL_Z + STRIP / 2, H - .034, "upper"))
g = STRIP / 2 + .0008
for r, (z0, z1, rn) in enumerate(rows):
    for i in range(len(xs) - 1):
        x0 = xs[i] + (g if i else .001)
        x1 = xs[i + 1] - (g if i < len(xs) - 2 else .001)
        zz0, zz1 = z0 + (.0008 if r else 0), z1 - (0 if r else .0008)
        ob = box(f"panel_{rn}_{i+1}", (x1 - x0, T - .0135, zz1 - zz0), ((x0 + x1) / 2, -.0135 - (T - .0135) / 2, (zz0 + zz1) / 2), root, walnut,
                 bevel=.0012, grain="x")
        # each board is cut from a different place in the veneer
        for l in ob.data.uv_layers[0].data:
            l.uv.x += .173 * (i * 2 + r); l.uv.y += .31 * (i + 3 * r)
for i, x in enumerate(COLS):
    for z0, z1, rn in rows:
        box(f"strip_vertical_{rn}_{i+1}", (STRIP, T - .017, z1 - z0 - .002), (x, -.0135 - (T - .017) / 2, (z0 + z1) / 2), root, alu, bevel=.0012)
box("strip_horizontal", (2 * IN - .004, T - .015, STRIP), (0, -.0135 - (T - .015) / 2, RAIL_Z), root, alu, bevel=.0012)
# plinth, capping rail and end frames
box("plinth", (2 * IN - .002, T - .004, .043), (0, -(T - .004) / 2 - .001, .0215), root, frame, bevel=.0015)
box("cap_rail", (2 * IN - .002, .048, .032), (0, -.025, H - .0165), root, frame, bevel=.003, seg=3)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"end_frame_{s}", (END_W, END_D, H + .012), (sx * (W / 2 - END_W / 2), -END_D / 2, (H + .012) / 2), root, frame, bevel=.004, seg=3, grain="z")

# double sockets, one above each bedside table
for sx, s in ((-1, "left"), (1, "right")):
    x, y = sx * SOCKET_X, -T
    p = prism(f"socket_{s}_plate", rounded_rect(.150, .086, .008, 5), -.0085, .0, root, white, bevel=.002, loc=(x, y, SOCKET_Z), smooth=40)
    for k, dx in enumerate((-.036, .036)):
        prism(f"socket_{s}_face_{k+1}", rounded_rect(.056, .056, .005, 4, c=(0, -.008)), -.0035, 0, root, white, bevel=.0012, loc=(x + dx, y - .0086, SOCKET_Z), smooth=40)
        bm = bmesh.new()                                    # three pin slots
        for c, sz in (((0, 0, .008), (.0045, .0012, .0085)), ((-.011, 0, -.014), (.0075, .0012, .0045)), ((.011, 0, -.014), (.0075, .0012, .0045))):
            bm_box(bm, sz, c)
        from_bm(f"socket_{s}_slots_{k+1}", bm, root, dark, loc=(x + dx, y - .0123, SOCKET_Z - .006))
        box(f"socket_{s}_switch_{k+1}", (.020, .004, .013), (x + dx, y - .0105, SOCKET_Z + .031), root, white, bevel=.0015)

finish(a, {
    "02_closeup_strips": dict(direction=(-.5, -1, .35), box=((.75, -.05, .6), (1.4, 0, .9)), lens=70),
    "03_end_frame": dict(direction=(.75, -1, .45), box=((1.05, -.08, .85), (1.5, 0, 1.18)), lens=70),
}, hero=(-.45, -1, .28))
