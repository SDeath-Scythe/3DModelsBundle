"""The corner of the white plastered frame, where the top meets the side. Both sloping faces meet in one clean edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("front-frame-corner")
bm = bmesh.new(); V = lambda *p: bm.verts.new(p)
# the top section's outline at x = 0, the side piece's outline at z = 0, and the one point where their inner edges meet
T = [V(0, .20, 0), V(0, 0, 0), V(0, 0, .70), V(0, -.55, 1.05), V(0, -.55, 2.25), V(0, -.53, 2.27), V(0, .18, 2.30), V(0, .20, 2.28)]
S = [V(-.24, -.55, 0), V(-.64, -.55, 0), V(-.64, .20, 0)]
q, o5, o6, o7, o8 = V(-.24, -.55, 1.05), V(-.64, -.55, 2.25), V(-.64, -.53, 2.27), V(-.64, .18, 2.30), V(-.64, .20, 2.28)
for f in ((T[1], T[2], q, S[0]), (T[2], T[3], q), (T[3], T[4], o5, S[1], S[0], q), (T[4], T[5], o6, o5), (T[5], T[6], o7, o6), (T[6], T[7], o8, o7),
          (T[7], T[0], S[2], o8), (S[1], o5, o6, o7, o8, S[2]), (T[0], T[1], S[0], S[1], S[2]), tuple(T)): bm.faces.new(f)
from_bm("frame", bm, root, white(), uv=1.2)
d = Vector((.24, .55, 0)).normalized()
box("light_line_side", (.016, .016, .6834), (-.0085, -.0295, .3417), root, glow(), bevel=0); box("light_rail_side", (.010, .020, .6990), (-.0215, -.0605, .3495), root, steel(), bevel=0)
box("light_line_turn", (.0165, .0370, .016), (-.0083, -.0190, .6915), root, glow(), bevel=0)
finish(a, {"02_closeup_inner_corner": dict(direction=(.6, -1, -.2), box=((-.35, -.5, .4), (.02, 0, 1.1)), lens=65),
           "03_from_below": dict(direction=(.6, -1, -.35), lens=55)}, hero=(.6, -1, -.1), lift=2.2)
