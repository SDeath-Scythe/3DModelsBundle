"""Plain plaster ceiling section, 2.4 x 2.4 m, with one round recessed light. The visible face is z = 0 and looks down."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

S, T = 2.40, .012
RL = .055                               # light opening radius

a = args()
root = start("ceiling-room")
plaster = mat("paint_white", "#f2f0ea", .7, normal="paint_n.jpg", nstr=.12)
trim = mat("metal_white", "#eeece7", .35)
steel = mat("metal_silver", "#cfcfce", .22, metal=1)
glow = mat("light_warm", "#fff3dc", .4, emit="#ffd9a0", estr=4)

# board with a real round hole
bm = bmesh.new(); N = 48
def sq(t):
    c, s_ = math.cos(t), math.sin(t); k = S / 2 / max(abs(c), abs(s_)); return (c * k, s_ * k)
A = [math.pi / 4 + 2 * math.pi * i / N for i in range(N)]
rows = []
for z in (0, T):
    rows.append([[bm.verts.new((RL * math.cos(t) * (1 - f) + sq(t)[0] * f, RL * math.sin(t) * (1 - f) + sq(t)[1] * f, z)) for t in A] for f in (0, .06, .25, .6, 1)])
for i in range(N):
    j = (i + 1) % N
    for k in range(4):
        bm.faces.new([rows[0][k][i], rows[0][k + 1][i], rows[0][k + 1][j], rows[0][k][j]])
        bm.faces.new([rows[1][k][j], rows[1][k + 1][j], rows[1][k + 1][i], rows[1][k][i]])
    bm.faces.new([rows[0][0][i], rows[0][0][j], rows[1][0][j], rows[1][0][i]])
    bm.faces.new([rows[0][4][j], rows[0][4][i], rows[1][4][i], rows[1][4][j]])
from_bm("ceiling_board", bm, root, plaster, uv=.6, smooth=30)
lathe("light_trim", [(RL - .003, .0002), (RL - .003, -.0035), (RL + .003, -.0050), (RL + .012, -.0030), (RL + .014, -.0002)], root, trim, 48)
lathe("light_reflector", [(RL - .004, .0002), (RL - .010, .020), (.030, .052), (.030, .053), (RL - .0085, .021), (RL - .0025, .0004)], root, steel, 48)
lathe("light_bulb", [(0, .0405), (.012, .0410), (.024, .0435), (.0285, .0500), (.0285, .056), (0, .056)], root, glow, 32)
lathe("light_can", [(0, .075), (RL - .0022, .075), (RL - .0022, T + .001), (RL - .0005, T + .001), (RL - .0005, .0765), (0, .0765)], root, steel, 32)

finish(a, {
    "02_closeup_light": dict(direction=(-.4, -1, -1.0), box=((-.10, -.10, -.01), (.10, .10, .02)), lens=70),
    "03_edge": dict(direction=(-.8, -1, -.35), box=((-1.2, -1.2, -.005), (-.9, -.95, .015)), lens=75),
}, hero=(-.55, -1, -.42), lift=2.4)
