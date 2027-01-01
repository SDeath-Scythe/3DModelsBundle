"""Two slatted sauna benches, one over the other, with a leaning back rest and two head rests. 1.96 m long, made for the sauna cabin. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("sauna-bench")
pn = pine(); W = 1.96
for k, (y0, top, n) in {"high": (-.055, .90, 5), "low": (-.545, .46, 5)}.items():
    boards(f"seat_{k}", n, (W, .084, .028), (0, -.0985, 0), (0, y0 - .042, top - .014), root, pn, .005, grain="x")
    d = .0985 * (n - 1) + .084
    for i in range(3):
        x = (i - 1) * (W / 2 - .060); box(f"rail_{k}_{i+1}", (.040, d - .020, .070), (x, y0 - d / 2, top - .0632), root, pn, bevel=.003, grain="y")
        for q, y in enumerate((y0 - .045, y0 - d + .045)): box(f"leg_{k}_{i+1}_{q+1}", (.0420, .042, top - .0984), (x, y, (top - .0984) / 2), root, pn, bevel=.003, grain="z")
    boards(f"apron_{k}", 2, (W, .020, .072), (0, 0, -.086), (0, y0 - d + .0110 + .0, top - .0700), root, pn, .003, grain="x")
boards("back_slats", 3, (W, .024, .080), (0, .0240, .0970), (0, -.0720, 1.110), root, pn, .005, grain="x")
for i in range(3): box(f"back_post_{i+1}", (.040, .016, 1.43), ((i - 1) * .80, -.0090, .7150), root, pn, bevel=.002, grain="z")
for i, s in enumerate((-1, 1)):
    for q in range(6):                                                 # a shallow dish of slats
        u = q - 2.5; box(f"head_rest_{i+1}_{q+1}", (.042, .300, .016), (s * (W / 2 - .215) + u * .046, -.300, .9390 + .0045 * u * u), root, pn, bevel=.003, grain="y").rotation_euler.y = -math.atan(.009 * u / .046)
    boards(f"head_rest_foot_{i+1}", 2, (.300, .026, .030), (0, .190, 0), (s * (W / 2 - .215), -.395, .9155), root, pn, .002)
finish(a, {"02_slats": dict(direction=(-.5, -1, .6), box=((-.98, -.95, .3), (-.3, 0, 1.0)), lens=65)}, hero=(-.65, -1, .45))
