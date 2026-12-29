"""Small water bottle with a blue cap and a plain label."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("water-bottle")
pet = mat("plastic_clear", "#dcebf2", .06, alpha=.38, coat=.5)
blue = mat("plastic_blue", "#2a6fc0", .4)
label = mat("paper_label", "#2a6fc0", .5)
band = mat("paper_white", "#f4f8fb", .5)
o = [(0, .0040), (.012, .0032), (.020, .0004), (.0255, .0010), (.0290, .0060), (.0300, .0130)]
for i in range(4): z = .022 + i * .011; o += [(.0300, z), (.0288, z + .0035), (.0288, z + .0065), (.0300, z + .0095)]
o += [(.0300, .0660), (.0292, .0680), (.0292, .1120), (.0300, .1140), (.0302, .1200), (.0285, .1340), (.0225, .1490), (.0150, .1600), (.0125, .1650), (.0122, .1700), (.0150, .1705), (.0150, .1725), (.0122, .1730), (.0122, .1880), (0, .1880)]
lathe("bottle", o, root, pet, 40)
lathe("label", [(.0295, .0695), (.0300, .0695), (.0300, .1105), (.0295, .1105), (.0295, .0695)], root, label, 48)
lathe("label_band", [(.0301, .0740), (.0307, .0740), (.0307, .0800), (.0301, .0800), (.0301, .0740)], root, band, 48)
bm = bmesh.new(); n = 60; pr = [(.0126, .1745), (.0158, .1745), (.0160, .1885), (.0150, .1912), (0, .1912)]
v = [[bm.verts.new(((r - (.0006 if (i % 2 and k in (1, 2)) else 0)) * math.cos(2 * math.pi * i / n), (r - (.0006 if (i % 2 and k in (1, 2)) else 0)) * math.sin(2 * math.pi * i / n), z)) for i in range(n)] for k, (r, z) in enumerate(pr[:-1])]
for p, q in zip(v, v[1:]):
    for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
bm.faces.new(v[-1]); bm.faces.new(v[0][::-1])
from_bm("cap", bm, root, blue, smooth=30)
finish(a, {
    "02_closeup_cap": dict(direction=(-.5, -1, .5), box=((-.025, -.025, .14), (.025, .025, .195)), lens=80),
    "03_label": dict(direction=(-.3, -1, .1), box=((-.03, -.03, .06), (.03, .03, .12)), lens=80),
}, hero=(-.6, -1, .4))
