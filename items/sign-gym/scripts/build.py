"""Door sign for the gym: a dark round-cornered plate with a dumbbell in brass and the word GYM. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-gym")
shape("bar", moved(rounded_rect(.088, .0090, .0040, 4), 0, C), root, brass)
for k, s in ((-1, "left"), (1, "right")):
    shape(f"disc_big_{s}", moved(rounded_rect(.0105, .0560, .0035, 5), k * .0235, C), root, brass, .0010)
    shape(f"disc_small_{s}", moved(rounded_rect(.0095, .0380, .0035, 5), k * .0362, C), root, brass, .0010)
word("GYM", root, brass)
done(a)
