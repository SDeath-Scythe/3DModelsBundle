"""Door sign for the meeting room: a dark round-cornered plate with a table with eight chairs in brass and the word MEETING. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-meeting")
shape("table", moved(rounded_rect(.034, .058, .0060, 6), 0, C), root, brass)
for k, s in ((-1, "left"), (1, "right")):
    for i in range(3): shape(f"chair_{s}_{i+1}", moved(rounded_rect(.0120, .0135, .0045, 5), k * .0265, C + (i - 1) * .0200), root, brass)
for k, s in ((-1, "low"), (1, "high")): shape(f"chair_{s}", moved(rounded_rect(.0150, .0120, .0045, 5), 0, C + k * .0385), root, brass)
word("MEETING", root, brass, .0195)
done(a)
