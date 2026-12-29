GOOD

Overall: a true horseshoe. Radius 0.74 m, centre 0.36 m over the springing, narrowing from 1.48 m to 1.293 m at the foot; crown 3.20 m over the floor. Foot 253.5 mm, two of them match the column. Moulded edge, closed top and ends, back like the front, no black faces.

1. SHOULD. The carving is not lined up with the arch: on the front there is a whole star in the upper left corner and none in the upper right, and the top row is cut by the frame (04_front). Every arch of the arcade repeats this.
   Fix: give `carved_field` its own UVs (keep_uv): u = x / .30 + .5, v = (z - 1.45) / .30. Then a star sits over the crown, both corners match, and the top row of stars fits whole between z 1.15 and 1.45. The scale is then the same as on the corner pier.
2. SHOULD, shared texture `plaster_carved` (also frieze, column, pier, door wall). The ground between the bands is a wavy zebra pattern that looks like wood grain or a contour map, not carved plaster (02_carving), and from a few metres the carving turns grey beside the cream plaster (room 02, 03, 05).
   Fix in make_zellige.py: `leaf = .5 + .5 * np.cos(D / 34 * 2 * np.pi)` (steps that follow the bands, 5 mm at a 30 cm repeat) in place of the angle formula, and `- .3 * deep` in place of `- .5 * deep`.
