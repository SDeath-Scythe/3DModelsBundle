# cup-and-saucer: review round 1

Verdict: **FIX**. The handle comes through into the cup at the top and does not touch the cup at the bottom.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **must: The top end of the handle sticks out inside the cup.** A white block shows on the coffee in pictures 01, 02 and 06, and in the viewer. The handle starts at radius .0378 and the inner wall there is .0401, so it is up to 2.4 mm inside.
2. **must: The bottom end of the handle floats.** Its end is at radius .0349 to .0353 and the outer wall there is .0335 to .0345, so there is up to 2.3 mm of air. Pictures 03 and 04 show the cut end beside the cup.
   - Fix for both, in the path `P`: the first two points become `(.0406, 0, .0495), (.0490, 0, .0503)` and the last two become `(.0430, 0, .0180), (.0330, 0, .0176)`. Tested in a copy: both ends finish inside the wall and nothing shows in the cup.
3. **could: The crema is a wide, flat orange band.** It is 5 mm wide with a hard edge. Fix: start the ring at .0375 instead of .0350, and use #8f5c2f.

## Checked and fine

- Cup 85 mm wide and 60 mm high, saucer 151 mm, handle opening large enough for a finger. The cup sits on the saucer's well.
- Coffee and crema are 0.3 mm or more apart, with no flicker.
