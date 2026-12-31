"""Four staff lockers side by side: a cream steel body with sage doors, air slots, number plates and latches. The back is on y = 0.
Each door hangs on its own pivot, "door_1" to "door_4", and opens to the left. Behind it are a shelf and a rail with two hooks."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lettering import *
N, CW, D, H, PL = 4, .300, .500, 1.800, .100
a = args()
root = start("staff-lockers")
body = mat("steel_cream", "#e2ddd0", .45, coat=.15)
door = mat("steel_sage", "#8fa394", .42, coat=.2)
steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
dark = mat("shadow_dark", "#2c3033", .8)
W, T = N * CW, .018; F = -D
box("plinth", (W - .02, D - .05, PL), (0, -D / 2 + .015, PL / 2), root, dark, bevel=0)
box("floor", (W, D - .0004, T), (0, -D / 2, PL + T / 2), root, body, bevel=.001)
box("back", (W - 2 * T, .010, H - PL - 2 * T), (0, -.0050, (PL + H) / 2), root, body, bevel=0)
prism("top", [(0, H + .110), (0, H - T), (-D, H - T), (-D, H)], -W / 2, W / 2, root, body, plane="yz", bevel=.0015)
for i in range(N + 1):
    x = -W / 2 + i * CW + (T / 2 if i == 0 else -T / 2 if i == N else 0)
    box(f"side_{i+1}", (T, D - .0102, H - PL - 2 * T - .0004), (x, -D / 2 - .0050, (PL + H) / 2), root, body, bevel=.0005, grain="z")
DT, GAP, SG = .020, .002, .0032; DH, DW = H - PL - 2 * T - 2 * GAP, CW - T - 2 * GAP - .002
for i in range(N):
    c = -W / 2 + CW * (i + .5) + (T / 4 if i == 0 else -T / 4 if i == N - 1 else 0); z0 = PL + T + GAP
    w = DW - (T / 2 if i in (0, N - 1) else 0)
    box(f"shelf_{i+1}", (w + 2 * SG, D - .06, .008), (c, -D / 2 + .018, 1.470), root, body, bevel=0)
    rod(f"rail_{i+1}", .0070, w + 2 * SG, (c, -.24, 1.430), root, steel, 16, axis="x")
    for k in (-1, 1): tube(f"hook_{i+1}_{'a' if k < 0 else 'b'}", [(c + k * .055, -.240, 1.423), (c + k * .055, -.244, 1.395), (c + k * .055, -.262, 1.378), (c + k * .055, -.284, 1.392)], .0030, root, steel, 8)
    pv = empty(f"door_{i+1}", root, (c - w / 2, F, 0)); L = lambda x, y, z: (x, y, z0 + z)
    # the leaf, with two groups of air slots cut through it
    zs, holes = [0], []
    for g in (.10, DH - .22):
        for k in range(5): zs += [g + .024 * k, g + .024 * k + .008]; holes.append((1, len(zs) - 2))
    zs.append(DH); slab(f"leaf_{i+1}", (0, w * .22, w * .78, w), zs, 0, .002, root, door, holes=holes, bevel=0, grain="z", loc=L(0, 0, 0), parent=pv)
    slab(f"leaf_rim_{i+1}", (0, .0020, w - .0020, w), (0, .0020, DH - .0020, DH), .0020, DT, root, door, holes=[(1, 1)], bevel=0, loc=L(0, 0, 0), parent=pv)
    prism(f"plate_{i+1}", rounded_rect(.060, .034, .006, 5), -.0022, -.0002, root, steel, bevel=.0005, loc=L(w / 2, 0, DH - .285), parent=pv)
    o = letters(f"number_{i+1}", str(i + 1), .026, root, dark, L(w / 2, -.0026, DH - .285), res=6, parent=pv)
    if i == 0: one(o)
    prism(f"latch_plate_{i+1}", rounded_rect(.030, .110, .008, 5), -.0040, -.0002, root, steel, bevel=.001, loc=L(w - .034, 0, .82), parent=pv)
    prism(f"latch_{i+1}", rounded_rect(.012, .062, .005, 5), -.0150, -.0038, root, steel, bevel=.002, seg=3, loc=L(w - .034, 0, .835), parent=pv)
    rod(f"lock_{i+1}", .0060, .0030, L(w - .034, -.0053, .785), root, dark, 20, axis="y", parent=pv)
finish(a, {
    "02_closeup_door": dict(direction=(-.5, -1, .2), box=((-.32, -.55, 1.35), (.02, -.4, 1.85)), lens=70),
    "03_closeup_latch": dict(direction=(-.6, -1, .2), box=((-.10, -.52, .80), (.02, -.48, 1.05)), lens=80),
}, hero=(-.62, -1, .30))
