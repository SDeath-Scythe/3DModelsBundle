FIX (one small thing, otherwise the best piece of the set)

Overall: right size for the court (1.99 m across, rim at 0.49 m, 1.13 m to the top of the water). Three repeats of the tile fit each side exactly and run round the corners. Water leaves the bowl at the low points of the scallops and lands in the ripples.

1. MUST. A black line runs under the inside of the marble rim (02_bowl, 03_star_tiles, 05_side). `wall` and `band` are both there from z .420 to .440, with faces in the same place (133 cm2 a side, 0.84 m2 on top): black in the pictures, blue and green flicker in a browser.
   Fix: in `wall` the two .440 values become .420.
2. NICE. The tile field is 340 mm high and the repeat 262 mm, so stars are cut at the top only. Put the star row in the middle: v = (z - .080 - .170) / rep + .5.
3. NICE. The water threads are as smooth as glass rods. Make the radius vary, +/- 15 % along the 16 falling ones, and leave two or three of them out.
