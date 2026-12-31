"""Card that hangs on a bedroom door handle and says do not disturb, with a moon on it. The hole is at the top; the back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args(); root = start("door-hanger")
teal = mat("card_teal", "#1f5a5a", .6); cream = mat("card_cream", "#f1ead9", .6)
# One outline: round the hole for the handle, out through the slit at the right, and round the card.
a0 = math.radians(28); ring = [(.0215 * math.cos(t), .0215 * math.sin(t)) for t in (a0 + (2 * math.pi - a0) * i / 44 for i in range(45))]
out = [(.040, 0), (.040, -.177), (.032, -.185), (-.032, -.185), (-.040, -.177), (-.040, .030), (.040, .030), (.040, .040 * math.tan(a0))]
prism("card", ring + out, -.0008, 0, root, teal, bevel=0)
m = [(.0155 * math.cos(t), -.068 + .0155 * math.sin(t)) for t in (math.radians(60 + 240 * i / 28) for i in range(29))]; q = [(.0075 + .0125 * math.cos(t), -.068 + .0125 * math.sin(t)) for t in (math.radians(258 - 156 * i / 24) for i in range(25))]
prism("moon", m + q, -.00115, -.0008, root, cream, bevel=0)
for i, (t, z) in enumerate((("DO NOT", -.108), ("DISTURB", -.121))): letters(f"words_{i + 1}", t, .0100, root, cream, (0, -.0011, z))
for i, z in enumerate((-.142, -.165)): box(f"line_{i + 1}", (.050, .0003, .0006), (0, -.00095, z), root, cream, bevel=0)
letters("words_3", "Good night", .0074, root, cream, (0, -.0011, -.1545))
finish(a, {"02_words": dict(direction=(-.3, -1, .1), box=((-.04, -.01, -.18), (.04, 0, -.05)), lens=75)}, hero=(-.4, -1, .15))
