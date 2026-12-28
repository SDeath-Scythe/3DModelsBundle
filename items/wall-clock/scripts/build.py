"""Round wall clock with a steel rim, for a row of world clocks. Back on y = 0, origin at the middle of the dial. The hands hang on their own pivots."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R = .15

a = args()
root = start("wall-clock")
steel = mat("metal_silver", "#cfcfce", .22, metal=1)
dial = mat("dial_white", "#f5f3ee", .5)
black = mat("ink_black", "#1a1a1a", .5)
red = mat("hand_red", "#a8322a", .5)
glass = mat("glass_clear", "#dfe9ea", .03, alpha=.10)

def yl(n, prof, m, seg=64, p=None): return lathe(n, prof, root, m, seg, axis="y", parent=p)      # profile (r, y)
yl("case", [(0, -.0005), (R - .010, -.0005), (R - .002, -.004), (R, -.012), (R, -.034), (R - .004, -.040), (R - .010, -.041), (R - .014, -.038), (R - .015, -.026), (0, -.026)], steel, 96)
yl("dial", [(0, -.0262), (R - .0155, -.0262), (R - .0155, -.0275), (0, -.0275)], dial, 96)
bm = bmesh.new()
for i in range(60):
    t = 2 * math.pi * i / 60; big = i % 5 == 0; l_, w_ = (.018, .0050) if big else (.006, .0016)
    r = R - .024 - l_ / 2
    b2 = bmesh.new(); bm_box(b2, (w_, .0006, l_)); M = Matrix.Rotation(t, 4, "Y") @ Matrix.Translation((0, 0, r)); b2.transform(M); b2.transform(Matrix.Translation((0, -.0279, 0)))
    me = bpy.data.meshes.new("t"); b2.to_mesh(me); b2.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
from_bm("dial_marks", bm, root, black)
def hand(n, ang, L, w0, w1, y, m, tail):
    p = empty(n, root, (0, y, 0)); p.rotation_euler = (0, math.radians(ang), 0)
    prism(f"{n}_blade", [(-w0 / 2, -tail), (w0 / 2, -tail), (w1 / 2, L), (-w1 / 2, L)], -.0010, 0, root, m, bevel=.0002, parent=p)
hand("hand_hour", 304, .070, .0085, .0060, -.0290, black, .016); hand("hand_minute", 50, .104, .0065, .0040, -.0306, black, .018); hand("hand_second", 180, .112, .0022, .0012, -.0322, red, .028)
yl("hand_cap", [(0, -.0334), (.0055, -.0334), (.0055, -.0352), (.0040, -.0362), (0, -.0364)], steel, 32)
yl("hand_axle", [(0, -.0276), (.0018, -.0276), (.0018, -.0333), (0, -.0333)], steel, 16)
yl("glass", [(0, -.0375), (R - .0150, -.0375), (R - .0150, -.0390), (0, -.0395)], glass, 96)

finish(a, {
    "02_closeup_dial": dict(direction=(-.4, -1, .3), box=((-.10, -.04, -.05), (.10, 0, .13)), lens=75),
    "03_side": dict(direction=(1, -.5, .15), box=((-.15, -.042, -.15), (.15, 0, .15)), lens=75),
}, hero=(-.5, -1, .15), lift=1.2)
