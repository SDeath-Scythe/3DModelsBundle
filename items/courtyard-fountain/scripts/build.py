"""Eight-sided fountain in star tiles with a marble bowl in the middle, water running over its rim."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("courtyard-fountain")
stone = mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3); g = glaze("glaze_blue", "#1f3f80"); inner = glaze("glaze_pool", "#2f7f93"); water = mat("water", "#a9d3d6", .04, alpha=.42, coat=.6); fall = mat("water_fall", "#e4f3f4", .10, alpha=.38)
k = 1 / math.cos(math.pi / 8); A_, W = .95, .15; SIDE = 2 * A_ * math.tan(math.pi / 8)
octo = lambda ap: [(ap * k * math.cos(math.pi / 8 + math.pi * i / 4), ap * k * math.sin(math.pi / 8 + math.pi * i / 4)) for i in range(8)]
def ringwall(name, prof, m, uv=.8, smooth=30):
    bm = bmesh.new(); V = [[bm.verts.new((x, y, z)) for x, y in octo(r)] for r, z in prof]
    for p, q in zip(V, V[1:] + V[:1]):
        for i in range(8): bm.faces.new((p[i], p[(i + 1) % 8], q[(i + 1) % 8], q[i]))
    return from_bm(name, bm, root, m, uv=uv, smooth=smooth)
ringwall("plinth", [(A_ - W, 0), (A_ + .030, 0), (A_ + .030, .070), (A_ + .022, .080), (A_ - W, .080)], stone)
ringwall("wall", [(A_ - W, .080), (A_ - .004, .080), (A_ - .004, .420), (A_ - W, .420)], inner)
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); o_ = octo(A_); rep = SIDE / 3
for i in range(8):
    (x0, y0), (x1, y1) = o_[i], o_[(i + 1) % 8]; f = bm.faces.new([bm.verts.new(p) for p in ((x0, y0, .080), (x1, y1, .080), (x1, y1, .420), (x0, y0, .420))])
    for l, u in zip(f.loops, ((0, 0), (SIDE, 0), (SIDE, .34), (0, .34))): l[lay].uv = (u[0] / rep, (u[1] - .170) / rep + .5)
from_bm("star_tiles", bm, root, wall_tiles(), smooth=0, keep_uv=True)
ringwall("band", [(A_ - W, .420), (A_ + .004, .420), (A_ + .004, .440), (A_ - W, .440)], g)
ringwall("rim", [(A_ - W - .02, .440), (A_ + .035, .440), (A_ + .047, .452), (A_ + .047, .478), (A_ + .035, .490), (A_ - W - .01, .490), (A_ - W - .02, .480)], stone, smooth=50)
f = bmesh.new(); f.faces.new([f.verts.new((x, y, .030)) for x, y in octo(A_ - W + .002)]); from_bm("basin_floor", f, root, inner)
f = bmesh.new(); f.faces.new([f.verts.new((x, y, .395)) for x, y in octo(A_ - W - .001)]); from_bm("water", f, root, water)
torus = lambda z, h, r0, r1, n=8: [(r0 + (r1 - r0) * math.sin(math.pi * i / n), z + h * i / n) for i in range(n + 1)]
lathe("stem", [(0, .030), (.170, .030), (.170, .44)] + torus(.44, .050, .150, .172) + [(.110, .500), (.078, .540), (.066, .600), (.074, .660)] + torus(.665, .040, .078, .100) + [(.090, .715), (.120, .760), (.150, .790)], root, stone, 48, smooth=50, uv=.8)
bm = bmesh.new(); N = 128; prof = [(.10, .775), (.24, .800), (.36, .850), (.425, .905), (.440, .930), (.432, .940), (.418, .936), (.400, .900), (.33, .862), (.22, .835), (.0, .828)]; V = []
for r, z in prof:
    t = max(0, (r - .20) / .24); V.append([bm.verts.new((rr_ * math.cos(b), rr_ * math.sin(b), z - .010 * t * t * (1 - abs(math.cos(8 * b))) ** 2)) for i in range(N) for b in [2 * math.pi * i / N] for rr_ in [r * (1 + .055 * t * abs(math.cos(8 * b)) ** .6 - .03 * t)]] if r else [bm.verts.new((0, 0, z))])
bm.faces.new(V[0][::-1])
for p, q in zip(V, V[1:]):
    for i in range(N): bm.faces.new((p[i], p[(i + 1) % N], q[(i + 1) % N], q[i]) if len(q) > 1 else (p[i], p[(i + 1) % N], q[0]))
from_bm("bowl", bm, root, stone, smooth=50, uv=.8)
cyl("bowl_water", .408, .004, (0, 0, .914), root, water, 64)
lathe("spout", [(0, .826), (.060, .826), (.056, .86), (.030, .90), (.026, .97), (.040, 1.0), (.044, 1.02), (.030, 1.03), (.012, 1.034), (0, 1.030)], root, stone, 32, smooth=50, uv=.8)
def jet(name, pts, r0, r1): tube(name, smooth_path(pts, 5), [r0 + (r1 - r0) * i / ((len(pts) - 1) * 5) for i in range((len(pts) - 1) * 5 + 1)], root, fall, 10)
for i in range(6):
    b = math.pi / 3 * i; c, s = math.cos(b), math.sin(b); jet(f"spout_water_{i+1}", [(c * q, s * q, z) for q, z in ((.010, 1.032), (.040, 1.105), (.095, 1.120), (.155, 1.050), (.195, .915))], .0045, .0065)
for i in range(16):
    b = math.pi / 8 * (i + .5); c, s = math.cos(b), math.sin(b); jet(f"rim_water_{i+1}", [(c * q, s * q, z) for q, z in ((.405, .922), (.432, .918), (.458, .850), (.476, .70), (.488, .55), (.494, .394))], .0075 * (1 + .18 * math.sin(i * 2.4)), .0045 * (1 + .18 * math.cos(i * 1.7)))
for i in range(16):
    b = math.pi / 8 * (i + .5); lathe(f"ripple_{i+1}", [(.020, 0), (.028, .004), (.036, 0)], root, fall, 20, loc=(.494 * math.cos(b), .494 * math.sin(b), .3955), smooth=60)
outward("stem")
finish(a, {"02_bowl": dict(direction=(-.5, -1, .4), box=((-.5, -.5, .6), (.5, .5, 1.15)), lens=60), "03_star_tiles": dict(direction=(-.3, -1, .25), box=((-.45, -1, 0), (.45, -.8, .5)), lens=70)}, hero=(-.6, -1, .75))
