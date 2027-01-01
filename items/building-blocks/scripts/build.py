"""Nineteen big wooden blocks built into a small castle gate. 0.62 m wide, 0.44 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("building-blocks")
k = [paint(c) for c in ("coral", "mustard", "sage", "sky")] + [wood()]; n = 0
def b(w, d, h, x, y, z, c, t=0):
    global n; n += 1; o = box(f"block_{n}", (w, d, h), (0, 0, 0), root, k[c], bevel=.005, seg=3); o.location = (x, y, z + h / 2 + .0002); o.rotation_euler = (0, 0, math.radians(t))
q = .080
for s in (-1, 1):
    x = s * .160; b(q, q, q, x, 0, 0, 3 if s < 0 else 0, s * 2); b(q, q, q, x, .002, .0804, 4, -3 * s); b(q, q, q, x - .001, 0, .1608, 1 if s < 0 else 2, 2 * s)
def arch():
    global n; n += 1; P = [(-.200, 0), (-.085, 0)] + [(.085 * math.cos(t), .080 * math.sin(t)) for t in (math.pi - math.pi * i / 20 for i in range(1, 20))] + [(.085, 0), (.200, 0), (.200, .110), (-.200, .110)]
    prism(f"block_{n}", P, -.040, .040, root, k[4], bevel=.005, loc=(0, 0, .2412))
arch()
for i, c in enumerate((0, 3, 1)): b(.060, .078, .050, -.140 + .140 * i, 0, .3516, c)
for i, (x, c) in enumerate(((-.140, 2), (.140, 1))): n += 1; prism(f"block_{n}", [(-.034, 0), (.034, 0), (0, .046)], -.036, .036, root, k[c], bevel=.004, loc=(x, 0, .4020))
n += 1; cyl(f"block_{n}", .032, .060, (0, 0, .4020), root, k[2], 40, bev=.005)
b(.160, q, .040, -.300, -.110, 0, 2, 28); b(q, q, q, .285, -.080, 0, 4, 20); n += 1; rod(f"block_{n}", .038, .120, (.100, -.175, .0382), root, k[1], 44, bev=.005, axis="x")
n += 1; cyl(f"block_{n}", .038, .076, (.283, -.081, .0804), root, k[0], 44, bev=.005); b(.120, .060, .040, -.060, -.150, 0, 3, -12); b(.060, .060, .060, -.280, -.108, .0404, 0, 10)
finish(a, {"02_blocks": dict(direction=(-.3, -1, .3), box=((-.2, -.05, .2), (.2, .05, .45)), lens=70)}, hero=(-.5, -1, .45))
