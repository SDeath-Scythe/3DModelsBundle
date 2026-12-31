# Review round 1: facade-cornice

Looked at: all 7 pictures, `scripts/build.py`, `check_item.py` (PASS, 9 parts, 1,084 triangles), the piece in the building GLB (measured, plus close pictures of my own). HIGH = must fix, MEDIUM = should fix, LOW = nice to have. Sizes in metres.

## Problems

- **HIGH: open corners at the roof line.** The side cornice ends at y 8.89, the back one at x 13.18, and both stand out .52. A .52 x .52 piece is missing at each back corner: the two raw ends and the brown board show, against the sky (page picture `e_back.jpg`, top left and top right corner). At the front corners the cornice stops as a raw slab beside the dark stone wing.
  Change: add a corner piece with a 45 degree cut and one bracket on the diagonal, or one on each side close to the corner, and a closed end for the front.
- **MEDIUM: black lines at the ends and along the back** (02, 05, 07). The brown board overlaps the white foot by 1 cm and the white top by 1 cm in the same end plane and the same back plane, so two colours fight.
  Change: board from z .010 to .350, so it meets them and does not overlap.
- **LOW: brackets are cut from flat board.** Side view 05 shows a stepped outline of straight lines. Change: six to eight points on an S curve, and a small white pad (.13 wide, .02 thick) under the top.
- **LOW: large plain top.** 03 and 06 show one flat white face. It is seen from the roof only. A drip groove under the front edge would do more from the ground.

## Checked and fine

Bracket spacing is .40 and stays .40 across a joint. No bracket floats: each goes 5 mm into the board and 3 mm into the top. Proportion to the building is good.

Verdict: FIX THEN PASS
