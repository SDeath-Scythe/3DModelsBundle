"""White ceramic basin on a pedestal, with a chrome mixer tap. Back on y = 0, stands on the floor."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, TOP = .56, .45, .85

a = args()
root = start("basin")
china = mat("ceramic_white", "#f3f3f0", .10, coat=.5)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
dark = mat("hole_dark", "#101112", .8)

d = lambda w, dd, z, back=0, e=2.4, eb=9: dshape(w, dd, z, back, e, eb)
# one closed skin: up the outside, over the rim, down into the bowl
R = [d(.17, .17, TOP - .200, -.05), d(.24, .24, TOP - .198, -.03), d(.36, .33, TOP - .165, -.012), d(.47, .395, TOP - .110, -.002), d(.532, .435, TOP - .055),
     d(.552, .447, TOP - .020), d(W, D, TOP - .010), d(W - .002, D - .001, TOP - .003, -.0005), d(W - .010, D - .006, TOP, -.003), d(W - .040, D - .024, TOP + .0005, -.012)]
bw, bd, bk = W - .095, D - .150, -.105       # bowl opening, with a tap ledge behind it
R += [d(bw + .012, bd + .012, TOP - .001, bk + .006, 2.3, 3.2), d(bw, bd, TOP - .006, bk, 2.3, 3.2), d(bw - .014, bd - .012, TOP - .022, bk - .006, 2.3, 3), d(bw - .050, bd - .040, TOP - .062, bk - .019, 2.2, 2.8),
      d(bw - .130, bd - .095, TOP - .100, bk - .044, 2.1, 2.4), d(bw - .260, bd - .180, TOP - .121, bk - .083, 2, 2), d(.075, .060, TOP - .1275, bk - .128, 2, 2), d(.046, .046, TOP - .1290, bk - .135, 2, 2)]
loft("basin", R, root, china, uv=.5, smooth=60)
P = [d(.235, .215, 0, -.045, 2.6, 3), d(.240, .220, .006, -.043, 2.6, 3), d(.238, .217, .030, -.044, 2.6, 3), d(.190, .180, .10, -.055, 2.5, 3), d(.165, .160, .25, -.060, 2.4, 3),
     d(.165, .160, .45, -.058, 2.4, 3), d(.195, .185, .58, -.045, 2.4, 3), d(.225, .215, TOP - .195, -.030, 2.4, 3), d(.226, .216, TOP - .180, -.030, 2.4, 3)]
loft("pedestal", P, root, china, uv=.5, smooth=60)
yb = bk - .158
lathe("drain", [(0, -.0015), (.012, -.0010), (.014, .0002), (.0205, .0010), (.0225, .0003), (.0225, -.003), (0, -.003)], root, chrome, 32, loc=(0, yb, TOP - .1275))
# overflow ring on the back of the bowl
o = lathe("overflow_ring", [(.0075, 0), (.0110, 0), (.0110, .0022), (.0095, .0032), (.0075, .0022)], root, chrome, 24, loc=(0, bk - .0145, TOP - .047))
o.rotation_euler = (math.radians(72), 0, 0)
o = cyl("overflow_hole", .0078, .0012, (0, bk - .0145, TOP - .047), root, dark, 20); o.rotation_euler = (math.radians(72), 0, 0)
# tap: body, spout and lever
ty = -.058
lathe("tap_body", [(0, 0), (.0255, 0), (.0255, .004), (.0225, .008), (.0215, .012), (.0210, .085), (.0195, .092), (0, .093)], root, chrome, 40, loc=(0, ty, TOP + .0008))
sp = smooth_path([Vector(p) for p in ((0, ty - .012, TOP + .055), (0, ty - .050, TOP + .068), (0, ty - .100, TOP + .066), (0, ty - .128, TOP + .050))], 8)
rings = []
for i, p in enumerate(sp):
    t = (sp[min(i + 1, len(sp) - 1)] - sp[max(i - 1, 0)]).normalized(); n = Vector((0, -t.z, t.y))
    rings.append([p + Vector((1, 0, 0)) * (.0145 * math.cos(b)) + n * (.0105 * math.sin(b)) for b in [2 * math.pi * k / 20 for k in range(20)]])
loft("tap_spout", rings, root, chrome, uv=.3, smooth=60)
lathe("tap_outlet", [(0, 0), (.0085, 0), (.0090, .002), (.0090, .012), (0, .012)], root, chrome, 24, loc=(0, ty - .1255, TOP + .0405))
lv = empty("tap_lever", root, (0, ty, TOP + .0948))
lathe("lever_cap", [(0, 0), (.0200, 0), (.0208, .003), (.0205, .016), (.0180, .022), (0, .0235)], root, chrome, 40, parent=lv)
loft("lever_arm", [[Vector((u, y, z + v)) for u, v in rounded_rect(w, .0060, .0028, 4)] for y, z, w in ((-.010, .0165, .016), (-.035, .0215, .0155), (-.070, .0300, .0140), (-.088, .0345, .0130))], root, chrome, dome=.003, uv=.3, parent=lv)

finish(a, {
    "02_closeup_tap": dict(direction=(-.6, -1, .65), box=((-.20, -.36, .74), (.20, -.02, .99)), lens=70),
    "03_bowl": dict(direction=(-.1, -.8, 1), box=((-.28, -.45, .72), (.28, 0, .9)), lens=60),
}, hero=(-.55, -1, .55))
