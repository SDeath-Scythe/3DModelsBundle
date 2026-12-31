"""Desert dunes at sunset on canvas, in an oak frame with a gap round the canvas. The picture is our own (tools/make_art.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

W, H, D = 1.24, .84, .042
a = args(); root = start("art-dunes")
oak = mat("wood_oak", "#cba677", .5, tex="wood_honey.jpg"); black = mat("board_black", "#23201e", .8)
B = .010                                              # face of the thin frame
moulding("frame", W, H, [(0, -.0008), (0, -D + .0014), (.0012, -D), (B - .0012, -D), (B, -D + .0014), (B, -.0100), (.034, -.0100), (.034, -.0008)], root, oak)
cw, ch = W - 2 * B - .014, H - 2 * B - .014           # 7 mm of dark gap all round
box("backing", (W - .069, .0040, H - .069), (0, -.0030, H / 2), root, black, bevel=0)
art = mat("print_dunes", "#ffffff", .7, tex="art_dunes.jpg", normal="linen_n.jpg", nstr=.10)
moulding("canvas_edge", cw, ch, [(.0004, -.0104), (.0004, -.0350), (.0030, -.0350), (.0030, -.0104)], root, mat("fabric_canvas", "#e9e4d8", .85), B + .007)
picture("canvas", cw, ch, -.0372, root, art, B + .007, t=.0022)
moulding("shadow_gap", W - 2 * B - .0010, H - 2 * B - .0010, [(0, -.0102), (.012, -.0102), (.012, -.0118), (0, -.0118)], root, black, B + .0005)
hangers(root, W, H)
finish(a, shots(W, H, D), hero=(-.45, -1, .12), lift=1.2)
