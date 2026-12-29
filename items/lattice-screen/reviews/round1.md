FIX

Overall: good shape, size (1.22 x 0.31 x 1.68 m) and wood. Shutters turned by the numbers from 0 to 100 degrees: they clear each other by 4 mm, the posts and the sill, and open the right way.

1. MUST. Black dots and diamonds on every joint of the lattice, plainly visible (02_lattice, 01, 03, 04). The strips lie through each other in the same plane (about 640 cm2 of doubled face), and the corners are open notches because the strips are too short.
   Fix in `star_grille` (_shared/moorish.py): length L + w * .9 in place of L + w * .3, and a depth that depends on the direction: `d + .0006 * (round(math.degrees(math.atan2(bz - az, bx - ax)) / 22.5) % 8)` in place of `d`. Then no two crossing strips share a plane and the corners close.
2. SHOULD. From behind there is a black frame round the back panel (07_back): panel, posts, sill and top all end at y 0.
   Fix: `back` centre y -.005 -> -.007.
3. NICE. The sides are only 14 round bars, so you look straight through the box (03, 05). The same star grille at the sides, or 24 bars, would hide the inside as a real one does.
