"""A bathroom mirror that leans forward from its two arms, so that someone sitting down can see themselves. 0.60 m wide and 0.80 m high. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("mirror-tilt")
m = steel(); gl = mat("mirror", "#eef2f3", .02, metal=1); p = empty("mirror_frame", root, (0, -.030, -.395)); A_ = math.radians(9); p.rotation_euler = (A_, 0, 0)
prism("frame", rounded_rect(.60, .80, .030, 8, (0, .395)), -.010, .010, root, m, bevel=.003, parent=p); prism("glass", rounded_rect(.584, .784, .024, 8, (0, .395)), -.0118, -.0104, root, gl, parent=p)
for i, s in enumerate((-1, 1), 1):
    box(f"foot_plate_{i}", (.040, .012, .050), (s * .230, -.006, -.390), root, m, .002); rod(f"foot_pin_{i}", .008, .044, (s * .230, -.020, -.390), root, m, 16, axis="y")
    yt = -.030 - .72 * math.sin(A_) + .010; box(f"arm_{i}", (.018, -yt - .004, .006), (s * .230, yt / 2 - .002, -.395 + .72 * math.cos(A_)), root, m, .0015); box(f"arm_plate_{i}", (.040, .006, .050), (s * .230, -.003, -.395 + .72 * math.cos(A_)), root, m, .002)
finish(a, {"02_arm": dict(direction=(-1, -.3, .3), box=((-.26, -.2, .2), (-.2, 0, .42)), lens=65)}, hero=(-.7, -1, .2))
