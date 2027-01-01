"""A standby diesel generator in a green steel house with vents, a control panel behind a door and an exhaust. 3.0 x 1.1 m, 1.9 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("generator")
g, dk, bk = steel("green"), steel("dark"), rubber(); W, D, H, z0 = 3.00, 1.10, 1.50, .220
for s in (-1, 1): box(f"skid_{'front' if s < 0 else 'back'}", (W, .110, .180), (0, s * (D / 2 - .055), .0902), root, dk, bevel=.006)
for i in range(4): box(f"skid_cross_{i+1}", (.090, D - .2208, .120), (-1.20 + .80 * i, 0, .0802), root, dk, bevel=.003)
box("fuel_tray", (W - .020, D - .020, .0390), (0, 0, .2000), root, bk, bevel=.004)
loft("house", [rr(W - .0 * k, D, .045, n=5) and [(x, y, z) for x, y in rr(W - 2 * k, D - 2 * k, .045, n=5)] for k, z in ((0, z0), (0, z0 + H - .060), (.020, z0 + H - .018), (.055, z0 + H))], root, g, smooth=40)
for s, t in ((-1, 0), (1, 180)):
    k = "front" if s < 0 else "back"; y = s * (D / 2 + .0160)
    for i, x in enumerate((-.92, .0, .92)):                             # doors with a vent, hinges and a handle
        box(f"door_{k}_{i+1}", (.86, .0120, 1.22), (x, s * (D / 2 + .0064), z0 + .70), root, g, bevel=.004, seg=3)
        if not (s < 0 and i == 2): louvre(f"vent_{k}_{i+1}", .62, .50, (x, s * (D / 2 + .0280), z0 + .92), root, g, 12, back=bk, turn=t)
        box(f"handle_{k}_{i+1}", (.030, .026, .140), (x + .37 * s * -1, s * (D / 2 + .0260), z0 + .66), root, bk, bevel=.005, seg=3); bolts(f"hinge_{k}_{i+1}", [(x + .405 * s, s * (D / 2 + .0128), z0 + .70 + v) for v in (-.45, 0, .45)], .016, .010, root, dk, "-y" if s < 0 else "y")
# the control panel behind a little door that opens
x, y = .92, -D / 2 - .0128; box("panel_plate", (.46, .0060, .42), (x, y - .0032, z0 + .95), root, mat("panel_dark", "#15181b", .35, coat=.4), bevel=.001); box("panel_screen", (.170, .0030, .090), (x - .100, y - .0080, z0 + 1.060), root, glow("screen", "#9fe0c0", 1.6), bevel=.0006)
text("400 V   50 Hz", .018, "panel_words", root, bk, (x - .100, y - .0102, z0 + 1.072), depth=.0008); text("READY", .024, "panel_ready", root, bk, (x - .100, y - .0102, z0 + 1.042), depth=.0008)
for i, (k, c) in enumerate((("green", "#43d17a"), ("amber", "#ffb43a"), ("red", "#ff4b3d"))): lathe(f"lamp_{k}", [(0, 0), (.0125, 0), (.0115, -.0060), (0, -.0090)], root, glow(k, c, 2.5 if i == 0 else .5), 24, axis="y", loc=(x + .055 + .050 * i, y - .0063, z0 + 1.085))
for i in range(2): lathe(f"gauge_{i+1}", [(0, 0), (.040, 0), (.042, -.006), (.039, -.0100), (0, -.0100)], root, mat("gauge_white", "#f1f0ea", .5), 40, axis="y", loc=(x - .130 + .100 * i, y - .0063, z0 + .920)); box(f"needle_{i+1}", (.0025, .0016, .030), (x - .130 + .100 * i + .007, y - .0174, z0 + .930), root, glow("red", "#ff4b3d", .5), bevel=0)
lathe("stop_button", [(0, 0), (.018, 0), (.018, -.012), (.030, -.014), (.032, -.024), (.024, -.032), (0, -.034)], root, mat("stop_red", "#c4231c", .35, coat=.5), 36, axis="y", loc=(x + .120, y - .0063, z0 + .910))
hg = empty("panel_door", root, (x + .255, y - .0160, z0 + .95)); box("panel_door_leaf", (.50, .0080, .46), (-.250, 0, 0), root, g, bevel=.003, parent=hg); box("panel_door_window", (.30, .0100, .24), (-.260, 0, .050), root, mat("glass_smoke", "#39424a", .08, alpha=.5), bevel=.002, parent=hg); box("panel_door_pull", (.018, .018, .080), (-.478, -.0131, 0), root, bk, bevel=.003, parent=hg)
louvre("intake", .80, 1.05, (-W / 2 - .0160, 0, z0 + .74), root, g, 16, back=bk, turn=-90); louvre("outlet", .80, 1.05, (W / 2 + .0160, 0, z0 + .74), root, g, 16, back=bk, turn=90)
lathe("exhaust_collar", [(.0600, 0), (.110, 0), (.110, .012), (.0600, .012), (.0600, 0)], root, dk, 40, loc=(1.05, .15, z0 + H + .0002)); cyl("exhaust", .052, .170, (1.05, .15, z0 + H + .0004), root, zinc(), 36)
p = empty("rain_cap", root, (1.103, .15, z0 + H + .1800)); lathe("rain_cap_lid", [(0, 0), (.062, 0), (.062, .005), (0, .009)], root, zinc(), 36, loc=(-.053, 0, 0), parent=p)
for s in (-1, 1): tube(f"lift_eye_{1 if s < 0 else 2}", [(s * .70 + .050 * math.cos(t), 0, z0 + H - .012 + .075 * math.sin(t)) for t in (math.pi * i / 16 for i in range(17))], .012, root, zinc(), 14)
box("name_plate", (.52, .0030, .100), (-.92, -D / 2 - .0146, z0 + .26), root, steel("light"), bevel=.0008); text("STANDBY POWER", .040, "name_words", root, g, (-.92, -D / 2 - .0170, z0 + .26), depth=.0012)
q = holed("warning", [(-.085, 0), (.085, 0), (0, .145)], [], 0, .0026, root, mat("sign_yellow", "#f2c230", .5), bevel=.0006, loc=(.0, -D / 2 - .0156, z0 + .18)); prism("warning_bolt", [(.010, .108), (-.020, .058), (-.002, .060), (-.014, .018), (.022, .070), (.004, .070)], 0, .0010, root, bk, loc=(0, -D / 2 - .0168, z0 + .185))
finish(a, {"02_panel": dict(direction=(.25, -1, .1), box=((.62, -.6, .9), (1.22, -.5, 1.45)), lens=75), "03_end": dict(direction=(-1, -.5, .3), box=((-1.5, -.55, .2), (-1.4, .55, 1.8)), lens=55)}, hero=(-.5, -1, .4))
