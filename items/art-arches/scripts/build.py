"""Tall print of warm and blue arches in a black frame, with a wide white mount behind glass. The picture is our own (tools/make_art.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

W, H = .74, 1.04
a = args(); root = start("art-arches")
framed(root, W, H, mat("wood_black", "#211e1c", .42), "arches", bar=.018, depth=.030, card=(.074, .074))
finish(a, shots(W, H), hero=(-.45, -1, .12), lift=1.2)
