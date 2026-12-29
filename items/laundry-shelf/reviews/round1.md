FIX

Overall: the best of the set. Right size (1.20 x 0.45 x 1.80 m), the wire shelves, sleeves and feet are very believable, nothing cuts into anything it shouldn't. Small faults in the baskets and the linen. The repo check prints PASS.

## Must
None.

## Should
1. The holes at both ends of each basket row are ragged. The columns reach x +-0.1955 from the basket middle, but the flat part of the wall ends at about +-0.18, so the last columns sink into the round corners.
   Fix: 11 columns in place of 13, from -0.155 (outer edge 0.1645).
2. The holes don't follow the slope of the wall: they stand 1.7 mm proud in the bottom row and only 0.1 mm in the top row, which can flicker from a distance.
   Fix: centre y = +-((d - .050) / 2 + .020 * (zz - z - .004) / .214 + .0002), with the same 0.0016 thickness: 1.0 mm proud in every row.
3. The rolled towels hang in the air: they start at z 0.347, the basket floor is at 0.206, so 14 cm of nothing below them, and you can look down into it at both ends (25 mm gap).
   Fix: three stacked rows, all of radius 0.043 and 0.27 long, local z of the middle: bottom row 0.050 with x -0.090, 0, 0.090; middle row 0.1235 with x -0.135 to 0.135 in steps of 0.090; the present top row at 0.197 in place of 0.190. Each row then rests on the one below, and the bottom row on the floor of the basket.
4. The folded sheets and towels look like solid blocks from the side: the front shows three folds per piece, the side is one flat face 42 mm high (56 mm for the towels). Clear in the linen close-up and from the left.
   Fix in `_shared/linen.py`, `bm_fold`: at both ends, inset each layer's face by 2 mm and push it 3 mm outwards, so a groove shows between the layers, every 14 mm. This also helps the housekeeping cart.

## Could
1. The labels on the jugs and powder boxes are blank. One plain word ("SOAP", "POWDER"), 0.018 high, would explain them.
2. All five rolls in a basket are the same height and evenly spaced. Move each up or down by 0 to 5 mm.
