"""A 2.4 m square of grey six-sided pavers for the ground outside. The walking surface is z = 0. It repeats in both directions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("pavers")
S, NX, NY = 2.40, 8, 10
w, dy = S / NX, S / NY
import random
rnd = random.Random(4)
tone = [mat("paver_1", "#8f8f8f", .93, normal="paint_n.jpg", nstr=.8), mat("paver_2", "#7f8082", .93, normal="paint_n.jpg", nstr=.8), mat("paver_3", "#9c9893", .93, normal="paint_n.jpg", nstr=.8)]
B = [bmesh.new() for _ in tone]
rows = {}
def clip(p, f, lim):                              # keep the part of a stone that lies inside the square
    out = []
    for a_, b_ in zip(p, p[1:] + p[:1]):
        da, db = f(a_) - lim, f(b_) - lim
        if da <= 1e-9: out.append(a_)
        if da * db < -1e-15: t = da / (da - db); out.append((a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t))
    return out
g = .004
for j in range(NY + 1):
    for i in range(NX + 1):
        cx, cy = -S / 2 + w * (i + (.5 if j % 2 else 0)), -S / 2 + dy * j
        hw, h1, h2 = w / 2 - g, dy * 2 / 3 - g * 1.15, dy / 3 - g * .6
        p = [(cx + hw, cy - h2), (cx + hw, cy + h2), (cx, cy + h1), (cx - hw, cy + h2), (cx - hw, cy - h2), (cx, cy - h1)]
        for ax in (0, 1):
            for sg in (-1, 1): p = clip(p, lambda q: sg * q[ax], S / 2) if p else p
        if len(p) < 3: continue
        k = rows.setdefault((i % NX, j % NY), rnd.choice((0, 0, 1, 2)))
        z = -.0005
        bm = B[k]; n0 = len(bm.verts)
        top = [bm.verts.new((*q, z)) for q in p]; low = [bm.verts.new((*q, -.06)) for q in p]
        bm.faces.new(top); bm.faces.new(low[::-1])
        for q in range(len(p)): bm.faces.new([low[q], low[(q + 1) % len(p)], top[(q + 1) % len(p)], top[q]])
        bmesh.ops.bevel(bm, geom=[e for e in bm.edges if set(e.verts) <= set(top) and not any(all(abs(abs(v.co[q]) - S / 2) < 1e-5 for v in e.verts) and abs(e.verts[0].co[q] - e.verts[1].co[q]) < 1e-5 for q in (0, 1))], offset=.005, segments=1, affect="EDGES")
for k, bm in enumerate(B): from_bm(f"stones_{k+1}", bm, root, tone[k], uv=.7)
box("sand_bed", (S - .004, S - .004, .04), (0, 0, -.029), root, mat("sand", "#6f6b64", 1), bevel=0)

finish(a, {
    "02_closeup_joints": dict(direction=(-.5, -1, .7), box=((-.4, -.4, -.02), (.3, .3, 0)), lens=65),
    "03_edge": dict(direction=(-.8, -1, .35), box=((-1.2, -1.2, -.06), (-.6, -.7, 0)), lens=65),
}, hero=(-.6, -1, .7))
