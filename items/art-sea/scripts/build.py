"""Square painting of a calm sea in a deep white frame that steps in to the picture. The picture is our own (tools/make_art.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

W, D = .94, .046
a = args(); root = start("art-sea")
white = mat("wood_white", "#ece7dc", .55); gold = mat("metal_gold_soft", "#c6a364", .38, metal=1)
moulding("frame", W, W, [(0, -.0008), (0, -D + .004), (.0012, -D + .0012), (.004, -D), (.034, -D), (.0375, -D + .0015), (.050, -.0240), (.056, -.0225), (.056, -.0110), (.050, -.0110), (.050, -.0008)], root, white)
s = W - .112
moulding("gold_edge", s - .0006, s - .0006, [(0, -.0215), (.0070, -.0195), (.0070, -.0150), (0, -.0150)], root, gold, .0563)
art = mat("print_sea", "#ffffff", .55, tex="art_sea.jpg", normal="linen_n.jpg", nstr=.16)
picture("canvas", s + .008, s + .008, -.0140, root, art, .052, t=.0025)
box("backing", (W - .102, .0060, W - .102), (0, -.0045, W / 2), root, mat("board_backing", "#a98f6d", .9), bevel=0)
hangers(root, W, W)
finish(a, shots(W, W, D), hero=(-.45, -1, .12), lift=1.2)
