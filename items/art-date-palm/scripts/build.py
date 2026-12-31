"""A leaf drawing in a slim brass frame, one of three that hang side by side. The picture is our own (tools/make_art.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

W, H = .46, .58
a = args(); root = start("art-date-palm")
framed(root, W, H, mat("metal_brass", "#b8935a", .32, metal=1), "palms", bar=.011, depth=.024, card=(.036, .036), at=(0.3333, 0, 0.6667, 1), lip=.004)
finish(a, shots(W, H, corner=.12), hero=(-.45, -1, .12), lift=1.2)
