"""A large leafy plant, 1.5 m high, with split leaves on long bent stems, in a round pale pot with dark soil."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("monstera-pot")
green = mat("leaf_green", "#3f6b35", .42, double=True, coat=.12); stemc = mat("stem_green", "#5d7a3a", .55)
lathe("pot", [(0, 0), (.145, 0), (.160, .010), (.205, .330), (.208, .345), (.204, .352), (.194, .350), (.188, .335), (.180, .300), (0, .298)], root, plaster("#e9e3d6"), 56)
rs = mat("soil_dark", "#3a2b22", 1)
lathe("soil", [(0, .2985), (.1795, .3005), (.1835, .318), (.10, .328), (0, .331)], root, rs, 40)
import mathutils
def half(t): return .0 if t <= 0 else (math.sin(math.pi * min(1, t) ** .60) ** .70) * .47        # half the width of the leaf along its length
def leaf_at(bl, bv, rnd, base, yaw, tilt, S, droop):
    M = Matrix.Translation(base) @ Matrix.Rotation(yaw, 4, "Z") @ Matrix.Rotation(tilt, 4, "Y"); side = rnd.uniform(-.25, .25)
    def P(t, v):                                                                         # t along the midrib from the stem to the tip, v across from -1 to 1
        y = half(t) * v; x = t - .05 + abs(v) * (.16 * t * (1 - t) * 2 - .34 * (1 - t) ** 3)
        return M @ Vector((x * S, y * S, S * (-droop * x * x + .12 * abs(y) - .55 * y * y + side * y * .5)))
    n, k, inner = 6, 4, .34; A = [.02] + [t + rnd.uniform(-.022, .022) for t in (.20, .36, .51, .65, .78)] + [.985]; mid = [bl.verts.new(P(.02, 0))]
    for i in range(n): mid += [bl.verts.new(P(A[i] + (A[i + 1] - A[i]) * j / k, 0)) for j in range(1, k + 1)]
    for s in (-1, 1):
        line = [[bl.verts.new(P(A[0], s * v)) for v in (.17, inner)]]
        for i in range(n): line += [[bl.verts.new(P(A[i] + (A[i + 1] - A[i]) * j / k, s * v)) for v in (.17, inner)] for j in range(1, k + 1)]
        for q in range(n * k):
            a_, b_ = [mid[q]] + line[q], [mid[q + 1]] + line[q + 1]
            for u in (0, 1): f = (a_[u], a_[u + 1], b_[u + 1], b_[u]); bl.faces.new(f if s > 0 else f[::-1])
        for i in range(n):                                                               # the lobes, with a narrow cut between each two
            a0, a1 = A[i], A[i + 1]; w = a1 - a0; old = [line[i * k + j][1] for j in range(k + 1)]; last = i == n - 1
            for v, g, rd in ((.40, .10, 0), (.55, .11, 0), (.72, .12, 0), (.86, .13, .01), (1.0, .20, .07)):
                gl, gr = (0 if i == 0 else g), (0 if last else g); new = []
                for j in range(k + 1):
                    f = j / k; t = a0 + w * (gl + (1 - gl - gr) * f); new.append(bl.verts.new(P(t, s * (v - rd * (2 * f - 1) ** 2))))
                for j in range(k): f = (old[j], new[j], new[j + 1], old[j + 1]); bl.faces.new(f if s > 0 else f[::-1])
                old = new
    bm_tube(bv, [P(.02 + .93 * i / 14, 0) for i in range(15)], [.0042 * S * (2.6 - 2.1 * i / 14) for i in range(15)], 5)      # the veins
    for s in (-1, 1):
        for i in range(n - 1): bm_tube(bv, [P(A[i] + (A[i + 1] - A[i]) * (.15 + .35 * min(1, v * 2)), s * v) for v in (.01, .2, .4, .6, .82)], [.0042 * S * w for w in (1.1, .9, .7, .5, .3)], 4)
    return P
N = 15
def plant(seed):
    """All leaves and stems; also counts the places where a stem would run through a leaf."""
    rnd = random.Random(seed); bl, bv, paths = bmesh.new(), bmesh.new(), []
    for i in range(N):
        yaw = i * 2.399 + rnd.uniform(-.3, .3); f = i / (N - 1); H = .74 + .72 * f + rnd.uniform(-.06, .06); out = .30 * (1 - f) + .13 + rnd.uniform(-.03, .06); S = .43 - .09 * f + rnd.uniform(-.03, .03)
        d = Vector((math.cos(yaw), math.sin(yaw), 0)); foot = Vector((d.x * .045, d.y * .045, .322)); end = d * out + Vector((0, 0, H))
        P = leaf_at(bl, bv, rnd, end, yaw, math.radians(rnd.uniform(-4, 6) + 34 * (1 - f)), S, .30); b = P(.045, 0)                      # the stem comes up from below to the foot of the leaf
        paths.append(smooth_path([foot, foot + d * .05 + Vector((0, 0, .30 * (H - .3))), b * .55 + foot * .45 + Vector((0, 0, .10 * H)), b - d * .035 - Vector((0, 0, .060)), b - Vector((0, 0, .0010))], 6))
    tree = mathutils.bvhtree.BVHTree.FromBMesh(bl)
    return sum(1 for p in paths for u, v in list(zip(p, p[1:]))[:-4] if tree.ray_cast(u, (v - u).normalized(), (v - u).length + .004)[0]), bl, bv, paths
best = None
for seed in range(90):
    t = plant(seed)
    if best is None or t[0] < best[0]:
        if best: best[1].free(); best[2].free()
        best = t
    else: t[1].free(); t[2].free()
    if best[0] == 0: break
print("stems through leaves:", best[0], "plan", seed)
_, bl, bv, paths = best; bs = bmesh.new()
for p in paths: bm_tube(bs, p, [.009 - .0045 * j / (len(p) - 1) for j in range(len(p))], 7)
from_bm("leaves", bl, root, green, smooth=70); from_bm("veins", bv, root, mat("vein_green", "#8fa667", .5), smooth=60); from_bm("stems", bs, root, stemc, smooth=60)
finish(a, {"02_closeup_leaves": dict(direction=(-.5, -1, .35), box=((-.45, -.5, .85), (.35, .2, 1.45)), lens=60),
           "03_closeup_pot": dict(direction=(-.5, -1, .5), box=((-.22, -.22, 0), (.22, .22, .50)), lens=65)}, hero=(-.6, -1, .25))
