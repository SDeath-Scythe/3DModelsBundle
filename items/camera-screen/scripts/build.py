"""A wide wall screen that shows six camera pictures of the hotel. 1.1 m wide, 0.64 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("camera-screen")
bk = mat("screen_black", "#101215", .35, coat=.5); W, H = 1.10, .64; box("shell", (W, .040, H), (0, -.0320, 0), root, bk, bevel=.006, seg=3); box("mount", (.30, .0118, .24), (0, -.0060, 0), root, steel("dark"), bevel=.002)
nx, ny = 3, 2; cw, ch = (W - .036) / nx, (H - .036) / ny; Y = -.0524; r = random.Random(4)
S = lambda k, c, e=1.0: mat("view_" + k, c, .5, emit=c, estr=e)
def q(nm, P, d, m): prism(nm, P, Y - d - .0006, Y - d, root, m)
names = ("FRONT DOOR", "LOBBY", "CAR PARK", "LIFTS", "CORRIDOR 4", "ROOF")
for j in range(ny):
    for i in range(nx):
        n = j * nx + i; x = (i - 1) * cw; z = (.5 - j) * ch; w, h = cw - .008, ch - .008; A, B, C, D = (x - w / 2, z - h / 2), (x + w / 2, z - h / 2), (x + w / 2, z + h / 2), (x - w / 2, z + h / 2); pt = lambda u, v: (x + w * u / 2, z + h * v / 2)
        floor_, wall_, far = ((S("f1", "#6d7a80"), S("w1", "#93a0a4"), S("b1", "#b9c4c4")), (S("f2", "#8a7f6c"), S("w2", "#a89c86"), S("b2", "#c6bca6")), (S("f3", "#4d555a"), S("w3", "#66727a"), S("b3", "#8fa3b0")))[n % 3]
        u = (-.30, .15, .0, .0, .0, .35)[n]; a_, b_ = .34, .22                         # a room in one-point view: floor, ceiling, two walls, the far wall
        I0, I1, I2, I3 = pt(u - a_, -b_), pt(u + a_, -b_), pt(u + a_, b_ + .1), pt(u - a_, b_ + .1)
        q(f"view_{n+1}_floor", [A, B, I1, I0], 0, floor_); q(f"view_{n+1}_left", [A, I0, I3, D], 0, wall_); q(f"view_{n+1}_right", [B, C, I2, I1], 0, wall_); q(f"view_{n+1}_far", [I0, I1, I2, I3], 0, far); q(f"view_{n+1}_top", [D, I3, I2, C], 0, S("sky", "#a9c6d6", 1.2) if n in (0, 2, 5) else far)
        dk = S("shape", "#2c3338", .6)
        if n in (1, 3, 4): q(f"view_{n+1}_door", [pt(u - .13, -b_), pt(u + .13, -b_), pt(u + .13, b_ - .02), pt(u - .13, b_ - .02)], .0008, dk)
        if n == 2:
            for k in range(3): cx, cz = -.62 + .55 * k, -.55; q(f"car_{k+1}", [pt(cx - .2, cz - .1), pt(cx + .2, cz - .1), pt(cx + .2, cz + .04), pt(cx + .11, cz + .08), pt(cx + .07, cz + .22), pt(cx - .09, cz + .22), pt(cx - .13, cz + .08), pt(cx - .2, cz + .04)], .0008, (dk, S("car", "#d8d8d2"), S("car2", "#a8443a"))[k])
        if n == 5: q("roof_machine", [pt(-.5, -.5), pt(.0, -.5), pt(.0, -.1), pt(-.5, -.1)], .0008, dk)
        if n == 0: q("entrance_glass", [pt(u - .24, -b_), pt(u + .24, -b_), pt(u + .24, b_), pt(u - .24, b_)], .0008, S("door_light", "#f4e6bf", 1.8))
        text(names[n], .0150, f"name_{n+1}", root, S("words", "#ffffff", 2), (x - w / 2 + .010, Y - .0014, z + h / 2 - .016), depth=.0006, align="LEFT"); cyl(f"rec_{n+1}", .0045, .0008, (0, 0, 0), root, glow("red", "#ff4b3d", 3), 16).matrix_local = Matrix.Translation((x + w / 2 - .014, Y - .0010, z + h / 2 - .016)) @ Matrix.Rotation(math.pi / 2, 4, "X")
finish(a, {"02_views": dict(direction=(-.25, -1, .1), box=((-.54, -.06, -.02), (.0, 0, .3)), lens=80)}, hero=(-.4, -1, .15))
