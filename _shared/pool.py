"""Billiard balls and cues, shared by the pool table and the cue rack."""
from hotelkit import *

BALL = .0286
COLOURS = ("#e8b81f", "#1c3f9e", "#c4261d", "#4b2a78", "#e06a1c", "#14663a", "#6e1a22", "#17171a")      # 1 to 8; 9 to 15 are the same ones with a stripe


def ball_mats():
    m = {"white": mat("ball_white", "#f3eee0", .08, coat=.6)}
    for i, c in enumerate(COLOURS): m[i + 1] = mat(f"ball_{i + 1}", c, .08, coat=.6)
    return m


def ball(name, n, loc, root, M, turn=(0, 0, 0)):
    """n = 0 is the cue ball, 1 to 15 the others. The white dots are where the numbers go."""
    N = 20
    prof = [(BALL * math.sin(math.pi * i / N) if 0 < i < N else 0, -BALL * math.cos(math.pi * i / N)) for i in range(N + 1)]
    bm = bmesh.new(); bm_lathe(bm, prof, 32)
    mats = [M["white"]] + ([M[(n - 1) % 8 + 1]] if n else [])
    if n:
        for f in bm.faces:
            z = abs(f.calc_center_median().z) / BALL
            col = z < .58 if n > 8 else z < .93
            if n > 8 and abs(f.calc_center_median().x) / BALL > .93: col = False
            f.material_index = 1 if col else 0
    return from_bm(name, bm, root, mats, loc=loc, rot=turn, smooth=180)


def cue_mats():
    return [mat("cue_tip", "#3f6f9c", .8), mat("cue_white", "#efece2", .3), mat("cue_maple", "#dcb77e", .28, coat=.3), mat("cue_black", "#18181a", .35, coat=.2), mat("cue_brown", "#6d3a22", .3, coat=.3)]


def cue(name, a_, b_, root, mats, **k):
    """A 1.45 m cue. a_ = the middle of the butt end, b_ = any point it aims at."""
    a_, d = Vector(a_), (Vector(b_) - Vector(a_)).normalized()
    cut = [(0, .0132, 3), (.004, .0145, 3), (.030, .0145, 3), (.031, .0144, 4), (.200, .0136, 4), (.201, .0136, 3), (.480, .0122, 3), (.481, .0122, 4), (.700, .0111, 4), (.701, .0111, 3), (.722, .0110, 3), (.723, .0110, 2), (1.415, .0065, 2), (1.416, .0065, 1), (1.440, .0063, 1), (1.441, .0062, 0), (1.448, .0058, 0), (1.452, .0030, 0)]
    bm = bmesh.new(); bm_lathe(bm, [(0, 0)] + [(r, z) for z, r, _ in cut] + [(0, 1.4525)], 18)
    for f in bm.faces:
        z = f.calc_center_median().z
        f.material_index = next((m for (z0, _, m), (z1, _, _) in zip(cut, cut[1:]) if z0 <= z <= z1), cut[-1][2] if z > 1 else 3)
    return from_bm(name, bm, root, mats, loc=a_, rot=d.to_track_quat("Z", "Y").to_euler(), smooth=60, **k)
