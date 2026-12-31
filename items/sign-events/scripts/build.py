"""Door sign for the event hall: a dark round-cornered plate with a microphone in brass and the word EVENT HALL. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-events")
shape("head", moved(rounded_rect(.0240, .0440, .0119, 10), 0, C + .018), root, brass, .0010)
A = [math.pi + math.pi * i / 24 for i in range(25)]; z = C + .010
arc = lambda r: [(r * math.cos(t), z + r * math.sin(t)) for t in A]
shape("holder", [(-.0225, z + .009), *arc(.0225), (.0225, z + .009), (.0180, z + .009), *arc(.0180)[::-1], (-.0180, z + .009)], root, brass)
shape("stem", moved(rounded_rect(.0050, .0150, .0008, 3), 0, z - .0222 - .0075), root, brass)
shape("foot", moved(rounded_rect(.0300, .0050, .0022, 4), 0, z - .0222 - .0150 - .0026), root, brass)
word("EVENT HALL", root, brass, .0165)
done(a)
