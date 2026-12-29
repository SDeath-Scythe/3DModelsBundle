"""Paper cups: two stacks in clear sleeves and one loose cup."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("paper-cups")
paper = mat("paper_white", "#f6f5f1", .75)
sleeve = mat("plastic_clear", "#eaf2f5", .12, alpha=.22, coat=.4)
H, RT, RB, T, STEP = .083, .0365, .0265, .0009, .0125
def cup(bm, c, n=48):
    k = (RT - RB) / H
    p = [(0, .0050), (RB - .0012, .0050), (RB - .0012, 0), (RB, 0), (RT, H - .0016), (RT + .0014, H - .0012), (RT + .0018, H), (RT + .0012, H + .0012), (RT, H + .0014), (RT - T - .0002, H + .0004), (RT - T - .0004, H - .002), (RB - T + k * .008, .008), (RB - .004, .0062), (0, .0062)]
    bm_lathe(bm, p, n, c)
def stack(name, x, y, n, lean):
    bm = bmesh.new()
    for i in range(n): cup(bm, (0, 0, i * STEP), 40)
    from_bm(name, bm, root, paper, loc=(x, y, .0008), smooth=50)
    top = (n - 1) * STEP + H; g = RT + .0034; N = 96; rings = []
    # the sleeve follows the lowest cup, then runs straight up and is gathered above the last one
    for z, r, w in ((0, RB + .0026, .0), (H * .5, (RT + RB) / 2 + .0030, .02), (H, g, .02), (H + (top - H) * .33, g, .03), (H + (top - H) * .66, g, .03), (top + .003, g, .03)):
        rings.append([Vector(((r * (1 + w * .4 * (1 + noise.noise(Vector((math.cos(2 * math.pi * i / N) * 2.2, math.sin(2 * math.pi * i / N) * 2.2, z * 26 + x * 90)))))) * math.cos(2 * math.pi * i / N), r * (1 + w * .4 * (1 + noise.noise(Vector((math.cos(2 * math.pi * i / N) * 2.2, math.sin(2 * math.pi * i / N) * 2.2, z * 26 + x * 90))))) * math.sin(2 * math.pi * i / N), z)) for i in range(N)])
    # the open end: soft uneven folds that grow towards a ragged edge
    for k in range(1, 7):
        q = k / 6; o = []
        for i in range(N):
            t = 2 * math.pi * i / N; w = noise.noise(Vector((math.cos(t) * 1.6, math.sin(t) * 1.6, 4 + x * 90)))
            f = .5 + .5 * math.sin(8 * t + 5 * w + x * 50)
            r = g * (1 - .02 * q) - q ** 1.3 * (.0085 * f + .0050 * (.5 + w)); o.append(Vector((r * math.cos(t), r * math.sin(t), top + .003 + q * (.0230 + .0055 * w + .0016 * f))))
        rings.append(o)
    bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rings]
    for q0, q1 in zip(R, R[1:]):
        for i in range(N): bm.faces.new((q0[i], q0[(i + 1) % N], q1[(i + 1) % N], q1[i]))
    from_bm(name.replace("cups", "sleeve"), bm, root, sleeve, loc=(x, y, .0004), smooth=60)
stack("cups_tall", .040, .030, 20, 0)
stack("cups_short", -.046, .012, 14, 0)
bm = bmesh.new(); cup(bm, (0, 0, 0), 64); from_bm("cup_loose", bm, root, paper, loc=(-.012, -.078, .0002), smooth=50)
finish(a, {
    "02_closeup_loose_cup": dict(direction=(-.4, -1, .75), box=((-.055, -.12, 0), (.03, -.035, .09)), lens=75),
    "03_stack_rims": dict(direction=(-.6, -1, .35), box=((-.01, -.01, .17), (.085, .075, .33)), lens=75),
}, hero=(-.6, -1, .45))
