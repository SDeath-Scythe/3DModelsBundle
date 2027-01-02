# Review round 1: gold-pan
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, plus extra views of a handle and of the rivets inside

## Problems
1. (high) The handles do not touch the pan. All four ends stop in the air in front of their round plates, and the cut end of the tube is open to see. Evidence: 02_closeup_handle, 01_hero, 03_closeup_inside, 07_back; build.py line 11, where the ends are 91 mm from the middle and the wall there is at 85 mm. Measured gap to the pan 3.5 mm, to the plates at least 1.1 mm. Change: put the first and last point of each handle at (.0795, -.0316, .0297) and (.0795, .0316, .0297), so the tube ends inside the plate and the wall. This does not come through on the inside.
2. (medium) The four rivets inside the pan float 2.6 mm off the wall, each with its shadow beside it. Evidence: 03_closeup_inside and extra views; build.py line 14, p - d * .0044. Change: p - d * .0016, so the foot of each rivet sits just in the wall.

## Checked and fine
- 18 cm wide and 4.2 cm high, 25 cm with the handles: right for a pan for eggs
- Inside is smooth, with a round turn from floor to wall
- The round plates lie against the sloping wall
- Matt black and gold read well, and the gold is not too bright
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
