# Review round 1: facade-band

Looked at: all 7 pictures, `scripts/build.py`, `check_item.py` (PASS, 2 parts, 48 triangles), the piece in the building GLB (measured, plus close pictures of my own). HIGH = must fix, MEDIUM = should fix, LOW = nice to have. Sizes in metres.

## Problems

- **HIGH: there is no way to turn a corner.** At the back corners the side band ends at y 8.89 and the back band at x 13.18, and both stand out .20. The outer .20 x .20 is missing, so the band has a notch at the corner. At the front corners the raw cut end shows in profile (page picture `t_o1.jpg`, left edge, above the granite).
  Change: add a corner piece with a 45 degree cut, and a closed end that turns back into the wall.
- **MEDIUM: the bronze strip is almost invisible.** It is .023 high, but the white slope above .062 lies in front of it, so only about 7 mm shows. In 01 and 04 it is a hairline, and on the building it is gone.
  Change: put it on the flat front face: `[(-.199, .220), (-.212, .220), (-.212, .250), (-.199, .250)]`.
- **MEDIUM: black square at each end** (02_closeup_end, 05_side). The end of the strip lies in the same plane as the end of the band, inside it. It will flicker where an end shows. The change above cures it, if the strip goes no more than 1 mm into the band.
- **MEDIUM: the foot is thinner than the corner blocks.** It stands out .05 and the blocks .055 to .060, so the blocks show in front of the foot of the band and bury the strip there. Change: foot at -.075, and move the next point out with it.
- **MEDIUM: 03_from_below is an empty grey picture.** The camera is under the studio floor. Raise `lift` or the direction.
- **LOW: the top is a hard, dead flat edge.** Change: a 4 mm bevel along the two front edges, not at the ends.

## Checked and fine

Sections meet end to end with no break in the profile. Size suits a floor of 3.20.

Verdict: FIX THEN PASS
