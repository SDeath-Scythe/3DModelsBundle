"""A round steel tank for diesel on two feet, with a level gauge, a filler cap and a tap. 1.6 m long, 0.9 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("fuel-tank")
m, dk = steel("light"), steel("dark"); R_, L, Z = .36, 1.50, .55
lathe("tank", [(0, -L / 2), (.16, -L / 2 + .012), (.27, -L / 2 + .045), (.335, -L / 2 + .095), (R_, -L / 2 + .160), (R_, L / 2 - .160), (.335, L / 2 - .095), (.27, L / 2 - .045), (.16, L / 2 - .012), (0, L / 2)], root, m, 72, axis="x", loc=(0, 0, Z), smooth=50)
for i, x in enumerate((-.42, .42)):
    lathe(f"band_{i+1}", [(R_ + .0004, x - .025), (R_ + .007, x - .025), (R_ + .007, x + .025), (R_ + .0004, x + .025), (R_ + .0004, x - .025)], root, zinc(), 72, axis="x", loc=(0, 0, Z))
    P = [(-.30, .0124), (.30, .0124), (.27, .30)] + [((R_ + .0078) * math.sin(t), Z - (R_ + .0078) * math.cos(t)) for t in (math.radians(46 - 92 * k / 20) for k in range(21))] + [(-.27, .30)]
    prism(f"foot_{i+1}", P, x - .030, x + .030, root, dk, plane="yz", bevel=.0); box(f"foot_plate_{i+1}", (.160, .70, .012), (x, 0, .0062), root, dk, bevel=.002); bolts(f"foot_bolts_{i+1}", [(x + sx * .055, sy * .31, .0124) for sx in (-1, 1) for sy in (-1, 1)], .011, .010, root, zinc())
lathe("filler", [(0, R_ - .01), (.055, R_ - .01), (.055, R_ + .050), (0, R_ + .050)], root, dk, 36, loc=(-.20, 0, Z)); lathe("filler_cap", [(0, 0), (.066, 0), (.068, .004), (.068, .030), (.062, .036), (0, .036)], root, mat("cap_red", "#b3271e", .45, coat=.3), 12, loc=(-.20, 0, Z + R_ + .0504), smooth=20)
tube("vent_pipe", smooth_path([(.25, 0, Z + R_ - .01), (.25, 0, Z + R_ + .16), (.25, .03, Z + R_ + .21), (.25, .08, Z + R_ + .20), (.25, .095, Z + R_ + .15)], 5), .016, root, zinc(), 16)
x = -L / 2; tube("level_glass", [(x - .035, -.10, Z - .19), (x - .035, -.10, Z + .17)], .009, root, mat("glass_clear", "#dfeef0", .05, alpha=.35), 14); tube("level_fuel", [(x - .035, -.10, Z - .186), (x - .035, -.10, Z + .060)], .0062, root, mat("diesel", "#c98a2b", .2), 12)
for i, (z, n_) in enumerate(((Z - .19, .012), (Z + .17, .012))): box(f"level_end_{i+1}", (.120, .030, .030), (x + .012, -.10, z), root, zinc(), bevel=.003)
tube("tap_pipe", [(x + .09, .12, Z - .20), (x - .050, .12, Z - .20)], .014, root, zinc(), 16); rod("tap_body", .024, .050, (x - .074, .12, Z - .20), root, mat("brass_tap", "#b08d45", .3, metal=1), 20, bev=.003, axis="x"); tube("tap_mouth", [(x - .078, .12, Z - .20), (x - .078, .12, Z - .265)], .012, root, mat("brass_tap", "#b08d45", .3, metal=1), 16); box("tap_lever", (.090, .014, .008), (x - .055, .12, Z - .160), root, mat("cap_red", "#b3271e", .45, coat=.3), bevel=.002); cyl("tap_stem", .006, .030, (x - .078, .12, Z - .1862), root, zinc(), 14)
text("DIESEL", .13, "words", root, dk, (0, -R_ - .0010, Z), depth=.006)
finish(a, {"02_end": dict(direction=(-1, -.5, .3), box=((-.85, -.3, .3), (-.7, .3, .9)), lens=65)}, hero=(-.6, -1, .4))
