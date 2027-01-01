"""A small round security camera for the ceiling with a dark glass dome. 0.13 m wide."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("dome-camera")
w = mat("shell_white", "#f3f2ee", .35, coat=.3); lathe("base", [(0, 0), (.062, 0), (.065, -.004), (.064, -.022), (.058, -.034), (.047, -.0380), (.0464, -.0300), (0, -.0300)], root, w, 64)
lathe("dome", [(.0462, -.0302), (.0462, -.0380), (.0440, -.0480), (.0360, -.0620), (.0220, -.0715), (0, -.0750), (0, -.0735), (.0215, -.0700), (.0350, -.0608), (.0426, -.0472), (.0446, -.0378), (.0446, -.0302), (.0462, -.0302)], root, mat("dome_smoke", "#14171b", .05, alpha=.55), 56)
p = empty("eye", root, (0, 0, -.0420)); p.rotation_euler = (math.radians(-35), 0, 0); rod("lens_body", .0165, .0200, (0, -.0100, 0), root, rubber(), 32, bev=.002, axis="y", parent=p); lathe("lens", [(0, -.0240), (.008, -.0228), (.011, -.0204), (0, -.0204)], root, mat("lens_blue", "#1c3a66", .05, coat=1), 28, axis="y", parent=p); cyl("status_lamp", .0016, .0010, (.052, .010, -.0372), root, glow("green", "#43d17a", 4), 12)
finish(a, {"02_dome": dict(direction=(-.3, -1, -.8), box=((-.06, -.06, -.07), (.06, .06, 0)), lens=90)}, hero=(-.4, -1, -.65), lift=4)
