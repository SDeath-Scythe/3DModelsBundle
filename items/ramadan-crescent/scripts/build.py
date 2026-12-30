"""Large standing crescent with a row of lights, a star and a small lantern that hangs from its tip. For a lobby or a photo corner."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-crescent")
br, lit, nv = gold(), warm(), navy(); R, ZC = .62, .80; T = 25
lathe("base", [(0, 0), (.260, 0), (.260, .022), (.250, .030), (.215, .034), (.205, .052), (.140, .062), (.090, .090), (.055, .130), (.045, .185), (0, .185)], root, nv, 64, smooth=35, uv=.4)
lathe("base_ring", [(.2145, .0335), (.219, .036), (.219, .044), (.214, .047), (.2045, .047), (.2045, .0335), (.2145, .0335)], root, br, 64, smooth=40)
out = crescent_pts(R, T, 96); D = .050
prism("crescent", out, -D, D, root, br, bevel=.006, loc=(0, 0, ZC), smooth=30, uv=.4)
k = crescent_in(R, .020, T, 80)
prism("crescent_field", k, -D - .003, D + .003, root, nv, bevel=.002, loc=(0, 0, ZC), smooth=30, uv=.4)
bl = bmesh.new(); n = 23                                        # lights along the middle of the crescent, on both sides
for i in range(n):
    t = math.radians(T + 62 + (360 - 124) * i / (n - 1)); u = Vector((math.cos(t), math.sin(t))); ax = Vector((math.cos(math.radians(T)), math.sin(math.radians(T)))) * .34 * R; b_ = u.dot(ax); r_in = b_ + math.sqrt(b_ * b_ - ax.length_squared + (.80 * R) ** 2); m = (R + r_in) / 2
    for sg in (-1, 1): bm_lathe(bl, [(.0125, 0), (.0115, sg * .006), (.007, sg * .011), (0, sg * .013)], 12, (u.x * m, sg * (D + .0032), ZC + u.y * m), axis="y")
from_bm("lights", bl, root, lit, smooth=60)
tip = Vector(max(out, key=lambda p: p[1])); hx = tip.x - .030; hz = ZC + tip.y - .060
bm = bmesh.new(); bm_mini_lantern(bm, (0, 0, 0), .30); LZ = hz - .20; LX = hx; from_bm("lantern", bm, root, [br, pane("amber")], loc=(LX, 0, LZ), smooth=30)
tube("lantern_chain", [Vector((LX, 0, hz + .02)), Vector((LX, 0, LZ + .012 * 0 - .004))], .0024, root, br, 8)
ZS = LZ - .30 - .150                                             # the star hangs under the lantern
prism("star", star_pts(.095), -.012, .012, root, gold_light(), bevel=.003, loc=(LX, 0, ZS), smooth=20); prism("star_light", star_pts(.066), -.0145, .0145, root, lit, bevel=.001, loc=(LX, 0, ZS), smooth=20)
tube("star_wire", [Vector((LX, 0, LZ - .295)), Vector((LX, 0, ZS + .088))], .0018, root, br, 8)
finish(a, {"02_lantern": dict(direction=(-.35, -1, .05), box=((LX - .40, -.08, LZ - .56), (LX + .12, .08, hz + .06)), lens=65), "03_base": dict(direction=(-.5, -1, .3), box=((-.28, -.26, 0), (.28, .26, .36)), lens=60)}, exposure=-.5, hero=(-.42, -1, .12))
