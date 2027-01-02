"""A sign that shows the direction of prayer: a dark plate with an arrow in a ring and the word in Arabic and in English. Turn it over on its long axis for an arrow to the other side. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from arabic import *

a = args()
root = start("qibla-sign")
W, H = .360, .160; dark, br = mat("plate_dark", "#22262b", .38, coat=.3), mat("brass_brushed", "#c8a45c", .28, metal=1)
prism("back_box", rounded_rect(W - .012, H - .012, .010, 5), -.0050, 0, root, dark); prism("plate", rounded_rect(W, H, .016, 8), -.0110, -.0052, root, dark, bevel=.0015, seg=3)
Y = (-.0135, -.0105); cx = -.110; R1, R2, n = .0520, .0475, 64
bm = bmesh.new(); V = [[bm.verts.new((cx + r * math.cos(2 * math.pi * i / n), y, r * math.sin(2 * math.pi * i / n))) for i in range(n)] for y in Y for r in (R1, R2)]
for i in range(n):
    j = (i + 1) % n
    for q in ((V[0][i], V[0][j], V[1][j], V[1][i]), (V[2][i], V[3][i], V[3][j], V[2][j]), (V[0][i], V[2][i], V[2][j], V[0][j]), (V[1][i], V[1][j], V[3][j], V[3][i])): bm.faces.new(q)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("ring", bm, root, br)
prism("arrow", [(cx - .0345, 0), (cx - .0060, .0270), (cx - .0060, .0095), (cx + .0330, .0095), (cx + .0330, -.0095), (cx - .0060, -.0095), (cx - .0060, -.0270)][::-1], *Y, root, br, bevel=.0006)
arabic("word_arabic", "القبلة", .066, root, br, (.056, -.0113, .0240)); letters("word", "QIBLA", .030, root, br, (.056, -.0113, -.0400), spacing=1.25, res=6)
finish(a, {"02_closeup": dict(direction=(-.4, -1, .3), box=((-.06, -.014, -.06), (.17, 0, .06)), lens=75)}, hero=(-.35, -1, .15))
