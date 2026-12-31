"""Door sign for the library: a dark round-cornered plate with an open book in brass and the word LIBRARY. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-library")
N = 12; f = lambda t: .0065 * math.sin(math.pi * t) - .004 * t
for k, s in ((-1, "left"), (1, "right")):
    x = lambda t: k * (.0014 + .0400 * t)
    top = [(x(i / N), C + .0245 + f(i / N)) for i in range(N + 1)]; low = [(x(i / N), C - .0215 + f(i / N)) for i in range(N + 1)]
    shape(f"page_{s}", top + low[::-1], root, brass, .0010)
    shape(f"cover_{s}", [(p, q - .0030) for p, q in low] + [(p, q - .0068) for p, q in low[::-1]], root, brass)
word("LIBRARY", root, brass, .0195)
done(a)
