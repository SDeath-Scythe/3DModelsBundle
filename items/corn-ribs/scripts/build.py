"""Eight curled ribs of grilled corn on a black plate, with herbs, chilli and a small cup of pink dip."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("corn-ribs")
lathe("plate", dish_prof(.130, .019, .117, .0052, .0135), root, matt(), 112, uv=.2); Z = .0068; rnd = random.Random(2); Y, B, C = bmesh.new(), bmesh.new(), bmesh.new(); RA = .070
def rib(x, y, z, rot, seed):
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rot, 4, "Z"); A = .70; n = 21; prof = [(-.0065, .0095), (-.0040, .0050), (.0030, .0030), (.0030, .0240), (-.0040, .0220), (-.0065, .0175)]; R_ = []
    for i in range(31):
        t = -A + 2 * A * i / 30; k = 1 if 0 < i < 30 else .8; R_.append([C.verts.new(M @ Vector(((RA + s * k) * math.cos(t) - RA, (RA + s * k) * math.sin(t), .0135 + (u - .0135) * k))) for s, u in prof])
    for p, q in zip(R_, R_[1:]): [C.faces.new((p[j], p[(j + 1) % 6], q[(j + 1) % 6], q[j])) for j in range(6)]
    C.faces.new(R_[0][::-1]); C.faces.new(R_[-1])
    for i in range(n):
        for j in range(4):
            t = -A + 2 * A * (i + .5) / n * 1.0; e = (j - 1.5) / 1.5; s = .0052 - .0022 * e * e; f = 1 - .25 * (i in (0, n - 1)); hot = noise.noise(Vector((t * 2.2 + seed, e * .8, seed * 3))) + rnd.uniform(-.22, .22) > .24
            bm_ball(B if hot else Y, M @ Vector(((RA + s) * math.cos(t) - RA, (RA + s) * math.sin(t), .0135 + e * .0098)), .0038 * f, 8, 5, (1.25, .96, .90), (M.to_3x3() @ Matrix.Rotation(t, 3, "Z")).to_4x4())
for i in range(5): rib(-.052 + .0222 * i, -.004 + rnd.uniform(-.003, .003), Z - .0014, rnd.uniform(-.015, .015), i + 1)
for i in range(3): rib(-.012 + rnd.uniform(-.003, .003), .034 - .0222 * i, Z + .0262, math.pi / 2 + rnd.uniform(-.015, .015) + .12, i + 7)
one_uv(Y, "corn", root, mat("corn_yellow", "#eeb52c", .40, coat=.2), .05, smooth=180); one_uv(B, "corn_grilled", root, mat("corn_grilled", "#a35a1b", .50), .05, smooth=180); one_uv(C, "cob", root, mat("corn_cob", "#ecd9a4", .8), .05, smooth=40)
lathe("dip_cup", [(0, .0014), (.0190, .0014), (.0200, 0), (.0220, 0), (.0262, .0060), (.0285, .0220), (.0278, .0230), (.0266, .0222), (.0245, .0080), (.0200, .0042), (0, .0040)], root, clay("#efeae0"), 64, (.083, -.004, Z), uv=.12)
pk = mat("sauce_pink", "#e59a78", .35, coat=.3); field("dip", .0264, lambda x, y: Z + .0185 + .0009 * math.sin(math.hypot(x - .083, y + .004) * 420 - math.atan2(y + .004, x - .083)) * (math.hypot(x - .083, y + .004) < .025), root, pk, 16, 56, (.083, -.004))
q = over(*[bpy.data.objects[n] for n in ("corn", "corn_grilled")]); S = [p for p in spread(560, .072, lambda x, y: q(x, y, -1), 5, (-.018, 0)) if p[2] > 0]; scatter("herbs", S[:95], root, herb("#4f7f34"), .0030, 4, "flake"); scatter("chilli", S[95:150], root, mat("chilli_red", "#a3221a", .6), .0021, 5, "flake"); scatter("cheese", S[150:215], root, mat("cheese_crumb", "#f6efdc", .8), .0026, 6)
scatter("dip_herbs", spread(9, .014, lambda x, y: Z + .0190, 2, (.083, -.004)), root, herb("#4f7f34"), .0024, 7, "flake")
finish(a, {"02_closeup_corn": dict(direction=(-.5, -1, .55), box=((-.09, -.06, 0), (.0, .03, .062)), lens=70),
           "03_closeup_dip": dict(direction=(.5, -1, .8), box=((.04, -.045, 0), (.12, .035, .04)), lens=70)}, hero=(-.42, -1, .75))
