"""White ceramic toilet with a cistern, seat and lid. Back on y = 0. The lid opens on its hinge. No photo shows the toilet, so this is a plain modern one."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

RIM = .400

a = args()
root = start("toilet")
china = mat("ceramic_white", "#f3f3f0", .10, coat=.5)
seatm = mat("plastic_white", "#f6f5f2", .25)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
water = mat("water", "#c9dfe4", .03, coat=.5)

BK = -.165                              # back of the bowl rim, just in front of the cistern
d = lambda w, dd, z, back=BK, e=2.2, eb=3.4: dshape(w, dd, z, back, e, eb)
# pan: floor skirt, narrowing waist, wide rim, then down inside
R = [d(.235, .545, 0, -.02, 2.8, 8), d(.240, .550, .006, -.018, 2.8, 8), d(.238, .546, .030, -.019, 2.8, 8), d(.215, .520, .12, -.020, 2.6, 8), d(.225, .535, .22, -.020, 2.5, 8), d(.290, .580, .310, -.020, 2.4, 7),
     d(.345, .615, .360, -.020, 2.3, 7), d(.362, .628, RIM - .020, -.020, 2.3, 7), d(.364, .630, RIM - .008, -.020, 2.3, 7), d(.358, .624, RIM - .001, -.023, 2.3, 7), d(.340, .606, RIM, -.032, 2.3, 7)]
iw, idp, ib = .255, .355, -.245
R += [d(iw + .010, idp + .010, RIM - .0005, ib + .005, 2.1, 2.3), d(iw, idp, RIM - .006, ib, 2.1, 2.3), d(iw - .002, idp - .002, RIM - .030, ib - .001, 2.1, 2.3), d(iw - .020, idp - .030, RIM - .090, ib - .006, 2.1, 2.2), d(iw - .075, idp - .110, RIM - .160, ib - .022, 2, 2),
      d(iw - .130, idp - .205, RIM - .205, ib - .035, 2, 2), d(.090, .110, RIM - .235, ib - .045, 2, 2)]
loft("pan", R, root, china, uv=.5, smooth=60)
loft("water", [d(.178, .243, RIM - .1615, ib - .0225, 2, 2), d(.176, .241, RIM - .1600, ib - .0235, 2, 2)], root, water, uv=.5)
# cistern and lid
def rr(w, dp, r, z, back): return [Vector((x, y, z)) for x, y in rounded_rect(w, dp, r, 6, (0, back - dp / 2))]
loft("cistern", [rr(.335, .118, .030, RIM + .0008, -.004), rr(.345, .126, .032, RIM + .010, -.002), rr(.365, .138, .034, RIM + .20, -.001), rr(.370, .140, .034, RIM + .345, -.001)], root, china, uv=.5, smooth=50)
loft("cistern_lid", [rr(.374, .143, .036, RIM + .3458, 0), rr(.384, .149, .038, RIM + .350, 0), rr(.386, .150, .038, RIM + .368, 0), rr(.380, .145, .036, RIM + .375, -.002), rr(.350, .117, .030, RIM + .378, -.014)], root, china, uv=.5, smooth=50)
lathe("flush_ring", [(.0215, 0), (.0290, 0), (.0290, .003), (.0270, .0045), (.0215, .0045)], root, chrome, 40, loc=(0, -.075, RIM + .3782))
for sx, s in ((-1, "small"), (1, "full")):
    n = 16; pts = [(sx * (.0008 + .0205 * math.cos(-math.pi / 2 + math.pi * i / n)), .0205 * math.sin(-math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
    prism(f"flush_button_{s}", pts, 0, .0055, root, chrome, plane="xy", bevel=.0008, loc=(0, -.075, RIM + .3785))
# seat ring and lid on one hinge line
hz = RIM + .022
hy = -.210
for sx, s in ((-1, "left"), (1, "right")):
    lathe(f"hinge_post_{s}", [(0, 0), (.0135, 0), (.0135, .004), (.0100, .007), (.0100, .024), (0, .024)], root, chrome, 24, loc=(sx * .078, hy - .004, RIM + .0004))
def local(P, oy=hy, oz=hz): return [Vector((p.x, p.y - oy, p.z - oz)) for p in P]
st = empty("seat", root, (0, hy, hz)); ld = empty("lid", root, (0, hy, hz))
so = lambda g, z: local(d(.366 - 2 * g, .427 - 2 * g, z, -.225 - g, 2.2, 3.4))
si = lambda g, z: local(d(.228 + 2 * g, .300 + 2 * g, z, -.262 + g, 2.1, 2.3))
z0, z1 = RIM + .0045, RIM + .0225
loft("seat_ring", [so(.004, z0), so(0, z0 + .004), so(0, z1 - .006), so(.005, z1), si(.006, z1), si(0, z1 - .005), si(0, z0 + .003), si(.003, z0)], root, seatm, closed=True, uv=.5, smooth=50, parent=st)
l0 = z1 + .0015
loft("seat_lid", [so(.012, l0), so(0, l0 + .002), so(-.001, l0 + .010), so(.004, l0 + .0165), so(.030, l0 + .0205), so(.080, l0 + .0225)], root, seatm, uv=.5, smooth=50, parent=ld)

finish(a, {
    "02_closeup_hinge": dict(direction=(-.7, -1, .7), box=((-.19, -.34, .38), (.10, 0, .78)), lens=70),
    "03_side_low": dict(direction=(1, -.55, .25), box=((-.18, -.65, 0), (.18, 0, .45)), lens=60),
}, hero=(-.65, -1, .5))
