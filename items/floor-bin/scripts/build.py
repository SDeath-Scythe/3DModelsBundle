"""Corridor floor bin: a steel cylinder with a dark open top and base ring."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R, H = .125, .60

a = args()
root = start("floor-bin")
steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
black = mat("plastic_black", "#1d1b1a", .5)
lathe("base_ring", [(0, 0), (R - .004, 0), (R + .002, .004), (R + .002, .024), (0, .024)], root, black, 64)
lathe("body", [(R - .0015, .0243), (R, .0255), (R, H - .032), (R - .0015, H - .0305), (R - .0100, H - .0305), (R - .0100, .0243), (R - .0015, .0243)], root, steel, 64)
lathe("top_ring", [(R - .040, H - .0300), (R + .002, H - .0300), (R + .003, H - .0270), (R + .003, H - .008), (R - .002, H - .001), (R - .010, H), (R - .030, H - .006), (R - .040, H - .014), (R - .040, H - .0300)], root, black, 64)
lathe("liner", [(0, .026), (R - .0110, .026), (R - .0110, H - .0308), (R - .0135, H - .0308), (R - .0135, .029), (0, .029)], root, black, 48)

finish(a, {
    "02_closeup_top": dict(direction=(-.5, -1, .8), box=((-.13, -.13, .5), (.13, .13, .61)), lens=70),
    "03_base": dict(direction=(-.5, -1, .3), box=((-.13, -.13, 0), (.13, 0, .14)), lens=70),
}, hero=(-.5, -1, .5))
