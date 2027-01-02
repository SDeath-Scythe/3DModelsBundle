"""Sign for a way or a room that works with a wheelchair: a dark round-cornered plate with a brass figure in a wheelchair and the word ACCESS. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-access")
def line(pts, w):
    """A thick line with round ends and corners, as an outline."""
    bm = None; P = [Vector(p) for p in pts]; L_, R_ = [], []
    for i, p in enumerate(P):
        t = ((P[min(i + 1, len(P) - 1)] - p).normalized() + (p - P[max(i - 1, 0)]).normalized()).normalized(); n = Vector((-t.y, t.x)); u = (p - P[max(i - 1, 0)]).normalized() if i else t; k = 1 / max(.5, u.dot(t))
        L_.append(p + n * w / 2 * k); R_.append(p - n * w / 2 * k)
    t = (P[-1] - P[-2]).normalized(); cap = [P[-1] + t * w / 2 * math.sin(b) + Vector((-t.y, t.x)) * w / 2 * math.cos(b) for b in (math.pi * q / 8 for q in range(1, 8))]
    t = (P[0] - P[1]).normalized(); cap0 = [P[0] + t * w / 2 * math.sin(b) + Vector((-t.y, t.x)) * w / 2 * math.cos(b) for b in (math.pi * q / 8 for q in range(1, 8))]
    return [tuple(v) for v in L_ + cap + R_[::-1] + cap0]
z = C + .004; shape("head", circle(.0085, -.0110, z + .0470), root, brass, .0006)
shape("body", line([(-.0100, z + .0290), (-.0070, z - .0010), (.0150, z - .0010), (.0250, z - .0270), (.0330, z - .0240)], .0088), root, brass, .0006)
shape("arm", line([(-.0060, z + .0165), (.0130, z + .0165)], .0066), root, brass, .0004)
ring = [(r * math.cos(t) - .0040, r * math.sin(t) + z - .0150) for r, seq in ((.0265, range(0, 41)), (.0205, range(40, -1, -1))) for t in (math.radians(138 + (338 - 138) * k / 40) for k in seq)]
shape("wheel", ring, root, brass); word("ACCESS", root, brass, size=.0185)
done(a)
