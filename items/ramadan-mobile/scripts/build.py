"""Ceiling piece: a brass ring on three chains with crescents, stars and small lanterns at different heights. Hangs from z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-mobile")
br, lit = gold(), warm(); R, ZR = .30, -.30; am, rd, bl = pane("amber"), pane("red"), pane("blue")
lathe("ceiling_cup", [(0, -.0003), (.055, -.0003), (.055, -.006), (.042, -.014), (.026, -.026), (.008, -.034), (0, -.034)], root, br, 40, smooth=40)
def round_ring(n, r, z, t): tube(n, [Vector((r * math.cos(2 * math.pi * i / 72), r * math.sin(2 * math.pi * i / 72), z)) for i in range(72)], t, root, br, 10, closed=True)
round_ring("ring_large", R, ZR, .006); round_ring("ring_small", R * .5, ZR, .0045)
for i in range(3): t = 2 * math.pi * i / 3; box(f"spoke_{i+1}", (2 * R, .007, .004), (0, 0, ZR), root, br, bevel=.001).rotation_euler.z = t / 2
bm = bmesh.new()
for i in range(3): t = 2 * math.pi * i / 3 + math.pi / 6; bm_tube(bm, [Vector((.012 * math.cos(t), .012 * math.sin(t), -.028)), Vector((R * math.cos(t), R * math.sin(t), ZR + .004))], .0020, 6)
from_bm("wires", bm, root, br, smooth=60)
threads = bmesh.new()
def hang(x, y, z): bm_tube(threads, [Vector((x, y, ZR)), Vector((x, y, z))], .0009, 5)
for i in range(12):                                             # the outside ring: crescent, star, lantern, star
    t = 2 * math.pi * i / 12; x, y = R * math.cos(t), R * math.sin(t); z = ZR - (.20, .34, .26, .46)[i % 4]; hang(x, y, z); k = i % 4; bm = bmesh.new(); tw = t * 1.7 + .4
    if k == 2: bm_mini_lantern(bm, (0, 0, 0), .15); from_bm(f"lantern_{i//4+1}", bm, root, [br, (am, rd, bl)[i // 4]], loc=(x, y, z - .010), smooth=30); continue
    pts, q = (crescent_pts(.052, 25, 28), .0495) if k == 0 else (star_pts(.036 if k == 1 else .046), .036 if k == 1 else .046)
    bm_plate(bm, pts, 0, 0, -.003, .003, 0, tw, 0); from_bm(f"{'crescent' if k == 0 else 'star'}_{i+1}", bm, root, gold_light(), loc=(x, y, z - q + .001), smooth=20)
for i in range(6):                                              # the inside ring: small lit stars
    t = 2 * math.pi * (i + .5) / 6; x, y = R * .5 * math.cos(t), R * .5 * math.sin(t); z = ZR - (.36, .54, .44)[i % 3]; hang(x, y, z); bm = bmesh.new(); bm_plate(bm, star_pts(.028), 0, 0, -.004, .004, 0, t, 0); from_bm(f"lit_star_{i+1}", bm, root, lit, loc=(x, y, z - .027), smooth=20)
hang(0, 0, ZR - .52); bm = bmesh.new(); bm_plate(bm, crescent_pts(.110, 25, 48), 0, 0, -.005, .005, 0, 0); from_bm("crescent_middle", bm, root, gold_light(), loc=(0, 0, ZR - .52 - .104), smooth=20)
bm = bmesh.new(); bm_plate(bm, star_pts(.036), 0, 0, -.004, .004); from_bm("star_middle", bm, root, lit, loc=(.052, 0, ZR - .52 - .100), smooth=20)
bm_tube(threads, [Vector((.052, 0, ZR)), Vector((.052, 0, ZR - .52 - .066))], .0009, 5)
from_bm("threads", threads, root, br, smooth=60)
finish(a, {"02_middle": dict(direction=(-.3, -1, .05), box=((-.18, -.1, -1.06), (.18, .1, -.72)), lens=70), "03_ring": dict(direction=(-.5, -1, .35), box=((-.32, -.32, -.62), (.32, .32, 0)), lens=60)}, lift=1.5, hero=(-.5, -1, -.05), exposure=-.5)
