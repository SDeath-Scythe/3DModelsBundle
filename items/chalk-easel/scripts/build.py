"""A child's easel with a chalkboard, a ledge with chalk and a few drawings. 0.6 m wide, 1.1 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("chalk-easel")
wd = wood(); cb = mat("chalk_board", "#2f4a41", .9); W = .60; A_ = 11
for s in (-1, 1):                                                      # two leaves that lean on each other
    k = "front" if s < 0 else "back"; e = empty(f"leaf_{k}", root, (0, s * .012, 1.085)); e.rotation_euler = (math.radians(s * A_), 0, 0); L = 1.080 / math.cos(math.radians(A_))
    for q in (-1, 1): box(f"post_{k}_{1 if q < 0 else 2}", (.036, .020, L), (q * (W / 2 - .018), 0, -L / 2 + .002), root, wd, bevel=.005, seg=3, parent=e)
    box(f"rail_{k}_top", (W - .0728, .020, .050), (0, 0, -.030), root, wd, bevel=.004, parent=e); box(f"rail_{k}_low", (W - .0728, .020, .050), (0, 0, -.600), root, wd, bevel=.004, parent=e); box(f"board_{k}", (W - .0728, .008, .5190), (0, 0, -.3150), root, cb, bevel=0, parent=e)
    if s < 0:
        box("ledge", (W - .010, .075, .012), (0, -.0480, -.6140), root, wd, bevel=.004, seg=3, parent=e); box("ledge_lip", (W - .010, .010, .022), (0, -.0804, -.5960), root, wd, bevel=.003, parent=e)
        ks = ("cream", "coral", "mustard", "sky", "sage")
        for i, c in enumerate(ks): rod(f"chalk_{i+1}", .0065, .058, (-.16 + .080 * i, -.050 + .008 * (i % 2), -.6012), root, mat("chalk_" + c, COLORS[c], .95), 14, bev=.0015, axis="x", parent=e)
        y = -.0046; ch = lambda c: mat("chalk_" + c, COLORS[c], .95); J = lambda nm, P, c: tube(nm, [(u, y, v) for u, v in P], .0026, root, ch(c), 6, parent=e)
        J("sun", [(.155 + .042 * math.cos(t), -.135 + .042 * math.sin(t)) for t in (.33 * i for i in range(20))], "mustard")
        for i in range(8): t = math.pi / 4 * i; J(f"ray_{i+1}", [(.155 + .054 * math.cos(t), -.135 + .054 * math.sin(t)), (.155 + .074 * math.cos(t), -.135 + .074 * math.sin(t))], "mustard")
        J("house", [(-.19, -.50), (-.19, -.36), (-.11, -.27), (-.03, -.36), (-.03, -.50), (-.19, -.50)], "cream"); J("house_door", [(-.13, -.50), (-.13, -.43), (-.09, -.43), (-.09, -.50)], "coral"); J("grass", [(-.24 + .02 * i, -.515 + .008 * (i % 2)) for i in range(25)], "sage")
        J("flower_stem", [(.09, -.51), (.092, -.45), (.09, -.40)], "sage"); J("flower", [(.09 + (.026 + .012 * math.cos(6 * t)) * math.cos(t), -.37 + (.026 + .012 * math.cos(6 * t)) * math.sin(t)) for t in (.13 * i for i in range(50))], "coral"); J("letters", [(-.20, -.20), (-.175, -.12), (-.15, -.20), (-.158, -.172), (-.192, -.172)], "sky")
rod("hinge", .010, W - .02, (0, 0, 1.092), root, wd, 20, bev=.002, axis="x")
for s in (-1, 1): box(f"stay_{1 if s < 0 else 2}", (.010, .190, .016), (s * (W / 2 - .0420), 0, .560), root, wd, bevel=.003)
finish(a, {"02_board": dict(direction=(-.25, -1, .25), box=((-.3, -.2, .45), (.3, 0, 1.08)), lens=65)}, hero=(-.5, -1, .3))
