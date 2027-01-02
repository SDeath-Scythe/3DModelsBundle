"""A small hanging lamp: a frosted glass globe under a short marble cylinder, on a thin black cord."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("marble-globe-lamp")
L = -1.50; r = .085; k = black()
lathe("ceiling_cup", [(0, -.026), (.030, -.026), (.046, -.020), (.050, -.010), (.050, 0), (0, 0)], root, k, 40)
g = L + 2 * r; top_ = g - .012 + .150
rod("cord", .0026, -.026 - top_ - .012 + .004, (0, 0, (-.024 + top_ + .010) / 2), root, k, 10)
lathe("cord_grip", [(0, top_ - .002), (.011, top_ - .002), (.011, top_ + .010), (.006, top_ + .018), (0, top_ + .018)], root, k, 24)
marble = mat("marble_grey", "#ffffff", .22, tex="marble_grey.jpg", coat=.3)
turned("marble", [(0, g - .012), (.046, g - .012), (.049, g - .009), (.049, top_ - .003), (.046, top_), (0, top_)], root, marble, 48, reps=(1, .6))
lathe("globe", [(0, L)] + [(r * math.sin(t), L + r - r * math.cos(t)) for t in [math.pi * i / 24 for i in range(1, 24)]] + [(0, L + 2 * r)], root, mat("globe_lit", "#fff3df", .25, emit="#ffdcae", estr=2.2, coat=.3), 48)
finish(a, {"02_closeup_lamp": dict(direction=(-.5, -1, .15), box=((-.1, -.1, -1.50), (.1, .1, -1.16)), lens=70),
           "03_from_below": dict(direction=(-.5, -1, -.7), box=((-.1, -.1, -1.50), (.1, .1, -1.16)), lens=70)}, hero=(-.5, -1, -.05), views=None, lift=2.5)
