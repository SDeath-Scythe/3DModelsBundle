"""A 2.4 m row of four kerb stones between a road and a pavement. The road is in front, on z = 0, and the pavement lies behind it, level with the top at 0.12 m. The back is on y = 0. It repeats end to end."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("kerb")
S, H, B = .60, .12, .15
P = [(0, -.06), (-B, -.06), (-B, H - .045), (-B + .008, H - .020), (-B + .024, H - .004), (-B + .045, H), (0, H)]
for i in range(4): prism(f"stone_{i+1}", P, -1.2 + S * i + .002, -1.2 + S * (i + 1) - .002, root, concrete(), plane="yz")
box("joint_bed", (2.4, B - .006, .121), (0, -B / 2 + .001, .0045), root, mat("mortar_dark", "#6f6b64", 1), bevel=0)

finish(a, {
    "02_closeup_joint": dict(direction=(-.6, -1, .5), box=((-.25, -.15, -.05), (.25, 0, .12)), lens=70),
    "03_end": dict(direction=(-1, -.8, .3), box=((-1.2, -.15, -.06), (-.8, 0, .12)), lens=70),
}, hero=(-.7, -1, .5))
