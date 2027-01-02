"""The outer corner of the white outside wall, one floor high, with the same fine shadow lines."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("outside-corner")
H, T, G, D = RISE, .24, .016, .014
box("corner_core", (T - D, T - D, H), (-D - (T - D) / 2, D + (T - D) / 2, H / 2), root, mat("render_shadow", "#a9a59c", .9), bevel=0, uv=1.2)
for k in range(3):
    h = H / 3; P = [(-T + G / 2, 0), (0, 0), (0, T - G / 2), (-D - .010, T - G / 2), (-D - .010, D + .010), (-T + G / 2, D + .010)]
    prism(f"field_{k+1}", P, h * k + G / 2, h * (k + 1) - G / 2, root, white(), plane="xy", bevel=.003, uv=1.2)
finish(a, {"02_closeup_joint": dict(direction=(.8, -1, .3), box=((-.24, 0, 1.2), (0, .24, 1.6)), lens=70),
           "03_closeup_top": dict(direction=(.8, -1, .7), box=((-.24, 0, 3.9), (0, .24, 4.2)), lens=70)}, hero=(.7, -1, .2))
