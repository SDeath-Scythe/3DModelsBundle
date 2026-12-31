"""Door sign for the courtyard: a dark round-cornered plate with a horseshoe arch and a fountain in brass and the word COURTYARD. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-courtyard")
FOOT, MID = C - .046, C + .010                                      # foot of the posts, middle of the round arch


def arch(r, w, n=40):
    """Outline of a horseshoe arch on posts: up the left post, round, down the right one. w = half the width between the posts."""
    t0 = math.asin((w - r) / r) if w < r else 0; low = math.acos(min(1, w / r))
    pts = [(-w, FOOT), (-w, MID - r * math.sin(low))]
    pts += [(-r * math.cos(t), MID + r * math.sin(t)) for t in [(-low) + (math.pi + 2 * low) * i / n for i in range(1, n)]]
    return pts + [(w, MID - r * math.sin(low)), (w, FOOT)]


frame("arch", arch(.0400, .0350), arch(.0345, .0290), root, brass)
for s in (-1, 1): shape(f"post_foot_{'left' if s < 0 else 'right'}", [(s * .0320 + p, q) for p, q in ((-.0050, FOOT - .0030), (.0050, FOOT - .0030), (.0050, FOOT + .0012), (-.0050, FOOT + .0012))], root, brass, .0006)
bowl = [(-.0190, C - .0230), (.0190, C - .0230)] + [(.0170 * math.cos(math.pi * i / 16), C - .0245 - .0085 * math.sin(math.pi * i / 16)) for i in range(17)]
shape("bowl", bowl, root, brass)
shape("stem", [(-.0032, C - .0335), (.0032, C - .0335), (.0050, C - .0440), (-.0050, C - .0440)], root, brass, .0004)
shape("fountain_foot", [(-.0130, C - .0435), (.0130, C - .0435), (.0150, C - .0478), (-.0150, C - .0478)], root, brass, .0006)
def jet(name, mid, wide):
    """A line of water: thick at its foot and thin at its end, always square to its own path."""
    n = len(mid) - 1; left, right = [], []
    for i, (x, z) in enumerate(mid):
        (a, b), (c, d) = mid[max(0, i - 1)], mid[min(n, i + 1)]; l = math.hypot(c - a, d - b); w = wide * (1 - .55 * i / n)
        left.append((x - (d - b) / l * w, z + (c - a) / l * w)); right.append((x + (d - b) / l * w, z - (c - a) / l * w))
    shape(name, left + right[::-1], root, brass)


jet("water_middle", [(0, C - .0225 + .030 * i / 6) for i in range(7)], .0017)
for s in (-1, 1): jet(f"water_{'left' if s < 0 else 'right'}", [(s * .0130 * t, C - .0225 + .019 * (1 - (1.55 * t - 1) ** 2)) for t in [.06 + .94 * i / 12 for i in range(13)]], .0014)
word("COURTYARD", root, brass, .0165)
done(a)
