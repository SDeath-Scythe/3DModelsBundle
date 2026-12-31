"""Brass counter bell on a dark wooden foot. The button on top goes down. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from artframes import picture

a = args(); root = start("desk-bell")
brass = mat("brass_polished", "#d9b469", .14, metal=1); wood = mat("wood_dark", "#5b4030", .38, tex="wood_walnut.jpg"); steel = mat("metal_dark", "#3a3b3d", .4, metal=.9); felt = mat("felt_dark", "#2d3338", .95)
cyl("felt", .038, .0015, (0, 0, 0), root, felt, 40)
lathe("foot", [(0, .0014), (.0405, .0014), (.0425, .0030), (.0425, .0070), (.0405, .0092), (.0360, .0105), (.0345, .0125), (0, .0125)], root, wood, 56, smooth=50)
lathe("ring", [(0, .0124), (.0300, .0124), (.0310, .0134), (.0300, .0146), (.0080, .0150), (.0055, .0170), (0, .0170)], root, brass, 48, smooth=50)
o = [(.0385, .0215), (.0392, .0222), (.0388, .0250), (.0375, .0300), (.0345, .0360), (.0290, .0415), (.0210, .0455), (.0120, .0474), (.0042, .0480)]
i = [(x - .0010 if x > .02 else x, z - .0012) for x, z in o[::-1]][:-1]
lathe("dome", o + i + [(.0373, .0216), (.0385, .0215)], root, brass, 64, smooth=60)
cyl("post", .0036, .0312, (0, 0, .0168), root, steel, 16); lathe("nut", [(0, .0470), (.0070, .0482), (.0072, .0496), (.0056, .0512), (0, .0512)], root, brass, 24, smooth=40)
b = lathe("button", [(0, .0505), (.0026, .0505), (.0026, .0572), (.0064, .0580), (.0076, .0600), (.0068, .0622), (.0040, .0635), (0, .0640)], root, brass, 28, smooth=60)
both_sides("dome")
finish(a, {"02_the_dome": dict(direction=(-.5, -1, .5), box=((-.04, -.04, .015), (.04, .04, .066)), lens=80)}, hero=(-.4, -1, .4))
