"""A wooden cloud for beside the playroom's door, with its name and three balloons. 0.42 m wide, 0.34 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("sign-playroom")
wd = wood(); P = [(1.15 * x, .92 * y) for x, y in cloud(.140, 7, (0, 0), .22)]
holed("cloud", P, [], -.014, -.0004, root, paint("cream"), bevel=.004, loc=(0, 0, 0)); text("Playroom", .062, "name", root, dark(), (0, -.0156, -.030), depth=.003)
for i, (x, z, k) in enumerate(((-.062, .068, "coral"), (0, .088, "mustard"), (.062, .068, "sky"))):
    bm = bmesh.new(); blob(bm, (.044, .014, .052), (x, -.0180, z), lump=0, sub=3); from_bm(f"balloon_{i+1}", bm, root, paint(k), smooth=80); tube(f"string_{i+1}", smooth_path([(x, -.0150, z - .026), (x * .7, -.0150, z - .050), (x * .3, -.0150, .012)], 4), .0009, root, dark(), 6)
finish(a, {"02_name": dict(direction=(-.25, -1, .1), box=((-.15, -.03, -.1), (.15, 0, .13)), lens=80)}, hero=(-.4, -1, .15))
