"""The place where cars cross the pavement: a grooved concrete drive with a plain strip at both ends, 4.8 m wide, with a sloping brick flare on each side that comes down from the pavement. It is as deep as the pavement with a kerb on both sides, 2.7 m. The drive is on z = 0, the pavement beside it is 0.12 m higher. The road is in front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("driveway-ramp")
W, F, D, H = 2.4, 1.2, 2.70, .12                 # half the drive, one flare, how deep, height of the pavement
drive = mat("concrete_drive", "#8d8981", .9, normal="paint_n.jpg", nstr=.5)
xs = [-W + .30 * i for i in range(17)]
prism("drive", [(x + dx, z) for x in xs[:-1] for dx, z in ((.012, -.012), (.020, 0), (.280, 0), (.288, -.012))] + [(W, -.10), (-W, -.10)], -D + .15, -.15, root, drive, plane="xz")
for i, y in enumerate((-.075, -D + .075)): box(f"strip_{i+1}", (2 * W, .15, .10), (0, y, -.05), root, drive, bevel=0)
for s, n in ((-1, "left"), (1, "right")):
    q = [(s * W, 0), (s * (W + F), H), (s * (W + F), -.10), (s * W, -.10)]
    prism(f"flare_{n}", q, -D + .15, 0, root, brick(), plane="xz", uv=1.6)
    prism(f"edge_{n}", q, -D, -D + .15, root, mat("concrete_light", "#b3aea5"), plane="xz", uv=1.2)

finish(a, {
    "02_closeup_grooves": dict(direction=(-.5, -1, .6), box=((-.6, -2.5, 0), (.3, -1.8, 0)), lens=65),
    "03_flare": dict(direction=(-.5, -1, .35), box=((-3.6, -2.6, -.05), (-2.0, -1.4, .12)), lens=60),
}, hero=(-.6, -1, .6))
