"""White coffee cup with its saucer, filled with coffee."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("cup-and-saucer")
china = mat("china_white", "#f7f5f0", .16, coat=.5)
coffee = mat("coffee", "#3a2012", .12, coat=.4)
crema = mat("coffee_crema", "#8f5c2f", .45)
lathe("saucer", [(0, .0030), (.036, .0030), (.0375, 0), (.0410, 0), (.0425, .0032), (.058, .0100), (.0745, .0168), (.0757, .0178), (.0750, .0188), (.0735, .0186), (.0575, .0128), (.0420, .0074), (.0300, .0062), (.0285, .0050), (0, .0050)], root, china, 80, smooth=55)
Z = .0052
lathe("cup", [(0, .0030), (.0200, .0030), (.0212, 0), (.0236, 0), (.0246, .0030), (.0300, .0090), (.0365, .0220), (.0405, .0400), (.0425, .0580), (.0427, .0595), (.0419, .0603), (.0410, .0596), (.0390, .0400), (.0350, .0230), (.0285, .0105), (.0200, .0062), (0, .0055)], root, china, 80, loc=(0, 0, Z), smooth=60)
P = smooth_path([Vector((.0406, 0, .0495)), Vector((.0490, 0, .0503)), Vector((.0600, 0, .0490)), Vector((.0640, 0, .0380)), Vector((.0560, 0, .0250)), Vector((.0430, 0, .0180)), Vector((.0330, 0, .0176))], 7)
rs = []
for i, p in enumerate(P):
    d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); n = Vector((d.z, 0, -d.x)); e = i / (len(P) - 1); w = .0092 - .0025 * math.sin(math.pi * e)
    rs.append([p + n * v + Vector((0, 1, 0)) * u for u, v in rounded_rect(w, .0046, .0020, 4)])
loft("cup_handle", rs, root, china, loc=(0, 0, Z), smooth=60)
lathe("coffee", [(0, 0), (.0402, 0), (.0408, .0009), (.0398, .0006), (0, .0006)], root, coffee, 64, loc=(0, 0, Z + .0500), smooth=40)
lathe("coffee_ring", [(.0375, .0007), (.0392, .0007), (.0400, .0012), (.0385, .0012), (.0375, .0009)], root, crema, 64, loc=(0, 0, Z + .0500), smooth=40)
finish(a, {
    "02_closeup_rim": dict(direction=(-.5, -1, .9), box=((-.045, -.045, .04), (.045, .045, .07)), lens=80),
    "03_handle": dict(direction=(.6, -1, .35), box=((.01, -.02, .01), (.07, .02, .07)), lens=80),
}, hero=(-.35, -1, .55))
