"""Chrome wall hook for a robe or a towel. Back on y = 0. z = 0 is the lowest point of the arm, where a hanger rests, 62 mm out from the wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("wall-hook")
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
Z = .012
o = lathe("wall_plate", [(0, 0), (.0255, 0), (.0255, .0050), (.0235, .0080), (.0130, .0098), (.0095, .0125), (.0070, .0145), (0, .0150)], root, chrome, 48, loc=(0, 0, Z), axis="y"); o.rotation_euler = (0, 0, math.pi)
def arm(name, pts, r, tip):
    p = smooth_path([Vector((0, y, z)) for y, z in pts], 9)
    rr = [r[0] + (r[1] - r[0]) * i / (len(p) - 1) for i in range(len(p))]
    tube(name, p, rr, root, chrome, 20)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=tip, matrix=Matrix.Translation(p[-1]))
    from_bm(name + "_ball", bm, root, chrome)
arm("arm", [(-.0105, Z), (-.030, .0030), (-.048, -.0043), (-.062, -.0055), (-.075, -.0025), (-.084, .0075), (-.088, .0220)], (.0062, .0050), .0085)
arm("arm_low", [(-.0105, Z - .003), (-.0190, -.0080), (-.0215, -.0280), (-.0300, -.0400), (-.0410, -.0385), (-.0470, -.0290)], (.0056, .0044), .0072)
finish(a, {
    "02_closeup": dict(direction=(-1, -.7, .5), box=((-.02, -.09, -.03), (.02, 0, .03)), lens=80),
    "03_side": dict(direction=(1, -.05, .05), lens=75),
}, hero=(-.9, -1, .45), lift=1.2)
