"""White footed bowl heaped with oranges, apples, bananas and grapes. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("fruit-bowl"); r = random.Random(4)
china = mat("ceramic_white", "#f6f5f1", .1, coat=.5)
M = [mat("fruit_orange", "#ee8421", .42, tex="food_skin.jpg"), mat("fruit_red", "#b02a26", .25, tex="food_skin.jpg", coat=.4), mat("fruit_green", "#9db64a", .28, tex="food_skin.jpg", coat=.4), mat("fruit_yellow", "#efc63a", .45, tex="food_skin.jpg"), mat("stem_brown", "#5b4127", .8), mat("grape", "#5e2745", .22, coat=.4)]
R, H = .165, .105
lathe("bowl", [(0, 0), (.066, 0), (.070, .003), (.066, .008), (.046, .018), (.044, .026), (.075, .036), (.120, .058), (.150, .086), (R - .002, H - .003), (R, H - .001), (R - .001, H + .001), (R - .006, H), (.143, .086), (.113, .063), (.070, .042), (0, .037)], root, china, 72, smooth=60)
bm = bmesh.new(); S = .076
def ball(k, x, y, z, d=S):
    F.blob(bm, (d, d, d * (.93 if k else .97)), (x, y, z), (r.uniform(-30, 30), r.uniform(-30, 30), r.uniform(0, 360)), r.random() * 9, .022, 1.4, 3, k, dent=.20 if k else .05)
    if k: F.sweep(bm, [(0, 0), (.004, 0), (.016, 0)], [.0016, .0013, .0018], 6, 4, F.place((x, y, z + d * .33), (0, -80 + r.uniform(-20, 20), r.uniform(0, 360))))
for i in range(6): t = math.radians(60 * i + 12); ball((0, 1, 0, 2, 0, 1)[i], .083 * math.cos(t), .083 * math.sin(t), .098)
ball(0, 0, 0, .085); ball(1, -.042, .034, .150, .074); ball(0, .046, .036, .152, .076); ball(2, .002, -.040, .150, .074)
for i in range(3): F.banana(bm, (.030 + .004 * i, .012 + .024 * i, .186 + .004 * i), (62 - 12 * i, 0, -12 + 7 * i), 1.12, 3, 4)
for i in range(58):                                         # grapes hang over the rim
    t = i / 57; w = .021 * (1 - t) ** .7 + .0065; q = math.radians(200) + r.uniform(-1, 1) * w / .13; d = .096 + .090 * min(1, t * 1.15); z = .146 - .042 * t - .055 * max(0, t - .70) / .30 + r.uniform(0, .020) * (1 - t)
    F.blob(bm, (.0195, .0195, .022), (d * math.cos(q), d * math.sin(q), z), (r.uniform(-40, 40), r.uniform(-40, 40), 0), i, .02, 1, 2, 5)
from_bm("fruit", bm, root, M, smooth=180, uv=.12)
finish(a, {"02_fruit": dict(direction=(-.5, -1, .7), box=((-.13, -.13, .07), (.13, .10, .22)), lens=70)}, hero=(-.45, -1, .5))
