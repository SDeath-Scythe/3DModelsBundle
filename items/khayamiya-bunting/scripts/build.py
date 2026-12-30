"""Row of cloth flags in the patchwork style of Ramadan tents, 1.80 m long. Both ends are at z = 0, so the next one hangs on from there."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("khayamiya-bunting")
L, DROP, N = 1.80, .10, 8; cl = lambda n, c: mat("fabric_" + n, c, .85, normal="linen_n.jpg", nstr=.3)
M = [cl("red", "#a3271f"), cl("navy", "#1d3566"), cl("cream", "#ece2c8"), cl("saffron", "#d1922c"), cl("green", "#23694a")]; P = sag(-L / 2, L / 2, DROP, 96)
def at(x): i = (x + L / 2) / L * 96; k = max(0, min(95, int(i))); return P[k].lerp(P[k + 1], i - k)
tube("cord", [p + Vector((0, 0, .002)) for p in P], .0045, root, M[2], 8)
FW, FH = .205, .270                                             # one flag
def flag(i):
    """A pointed flag in layers of cloth. Every layer lies a little in front of the one below, on both sides."""
    x = -L / 2 + L * (i + .5) / N; a0, a1 = at(x - FW / 2), at(x + FW / 2); tilt = math.atan2(a1.z - a0.z, FW); base, two = (0, 3) if i % 2 == 0 else (1, 0); bm = bmesh.new()
    def layer(pts, k, mi):                                      # cut into rows, so that the cloth can wave
        t = .0012 + .0011 * k; bm_prism(bm, pts, -t, t, mi)
    pent = lambda k: [(-FW / 2 * k, 0 if k == 1 else -.018), (-FW / 2 * k, -FH * .52 - (1 - k) * .02), (0, -FH + (1 - k) * .16), (FW / 2 * k, -FH * .52 - (1 - k) * .02), (FW / 2 * k, 0 if k == 1 else -.018)]
    layer(pent(1), 0, base); layer(pent(.88), 1, 2); layer(pent(.80), 2, base); C = -FH * .40
    S = lambda R, n, r, t: [(p, q + C) for p, q in star_pts(R, n, r, t)]
    layer(S(.074, 8, .72, 90), 3, 2); layer(S(.065, 8, .70, 90), 4, two); layer(S(.047, 8, .62, 67.5), 5, 2); layer(S(.036, 8, .60, 90), 6, 4 if i % 2 == 0 else 3); layer([(.013 * math.cos(t), .013 * math.sin(t) + C) for t in (2 * math.pi * k / 16 for k in range(16))], 7, 2)
    for s in (-1, 1): layer([(s * .076 + p, -.036 + q) for p, q in star_pts(.013, 4, .5, 90)], 3, 3 if base else 2)
    layer([(p, -FH * .80 + q) for p, q in star_pts(.017, 4, .55, 90)], 3, 3)
    K = [-FW / 2 + FW * j / 10 for j in range(11)]               # every layer is cut along the same upright lines and bends only there, so no layer comes through another
    for x_ in K[1:-1]: bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=(x_, 0, 0), plane_no=(1, 0, 0), dist=1e-6)
    wave = lambda q: .007 * math.sin(q * 26 + i * 1.7)
    for v in bm.verts:
        j = max(0, min(9, int((v.co.x + FW / 2) / FW * 10 + 1e-6))); t = (v.co.x - K[j]) / (K[j + 1] - K[j]); v.co.y += wave(K[j]) * (1 - t) + wave(K[j + 1]) * t - v.co.z * .05 * math.sin(i * 2.1)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    o = from_bm(f"flag_{i+1}", bm, root, M, loc=(x, 0, (a0.z + a1.z) / 2 - .001), smooth=0, uv=.12); o.rotation_euler = (0, -tilt, 0)
for i in range(N): flag(i)
finish(a, {"02_flags": dict(direction=(-.25, -1, .02), box=((-.24, -.02, -.37), (.24, .02, -.08)), lens=70), "03_back": dict(direction=(.5, 1, .1), box=((-.9, -.02, -.32), (-.3, .02, 0)), lens=65)}, lift=1, hero=(-.35, -1, .04))
