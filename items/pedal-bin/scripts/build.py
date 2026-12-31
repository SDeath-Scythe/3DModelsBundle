"""Small steel pedal bin for a hotel bathroom, with a lid that opens. The front with the pedal faces -Y. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("pedal-bin")
steel = mat("metal_brushed", "#c9cbcc", .28, metal=1); black = mat("plastic_black", "#1f1f21", .5); chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1); inner = mat("plastic_grey", "#5a5c5e", .55)
R, H = .084, .235
lathe("foot", [(0, 0), (R - .002, 0), (R, .002), (R, .017), (R - .002, .019), (0, .019)], root, black, 72, smooth=35)
lathe("body", [(R - .003, .019), (R - .001, .019), (R - .001, H), (R - .002, H + .001), (R - .003, H), (R - .003, .019)], root, steel, 80, smooth=35)
lathe("bucket", [(0, .030), (R - .012, .030), (R - .007, H + .002), (R - .004, H + .003), (R - .004, H + .0005), (R - .009, H - .001), (R - .0135, .0320), (0, .0320)], root, inner, 64, smooth=35)
lid = empty("lid", root, (0, R - .004, H + .004))
lathe("lid_shell", [(0, .0265), (.030, .0255), (.058, .0200), (R - .006, .0090), (R, .0010), (R - .0010, 0), (R - .0040, .0004), (.056, .0175), (.030, .0232), (0, .0240)], root, steel, 80, loc=(0, -(R - .004), 0), smooth=60, parent=lid)
rod("hinge", .0045, .040, (0, R + .001, H + .004), root, black, 16, axis="x"); box("hinge_arm", (.018, .006, .060), (0, R + .0015, H - .026), root, black, bevel=.002)
box("pedal_arm", (.012, .026, .005), (0, -R - .010, .012), root, chrome, bevel=.0015); prism("pedal", rounded_rect(.050, .024, .009, 6, (0, -R - .032)), .0095, .0145, root, chrome, plane="xy", bevel=.0015)
tube("handle", smooth_path([(-.030, R + .0005, H - .060), (-.030, R + .012, H - .062), (-.022, R + .014, H - .074), (.022, R + .014, H - .074), (.030, R + .012, H - .062), (.030, R + .0005, H - .060)], 5), .0026, root, chrome, 10)
finish(a, {"02_pedal": dict(direction=(-.5, -1, .3), box=((-.06, -.13, 0), (.06, -.04, .06)), lens=70)}, hero=(-.6, -1, .45))
