# Review round 1: round-stage
Looked at: all 7 pictures, scripts/build.py, item.json, parts tested against each other

## Problems
1. (low) The light line stops suddenly in the middle of each side: the last 60 cm to the back stay black, with a hard cut from light to dark. Evidence: 03_closeup_edge, 05_side; build.py line 15 follows only front(.045), which ends at y -.60. Change: start and end the line at the back: add (-W / 2 + .045, -.02) before and (W / 2 - .045, -.02) after the points of front(.045).

## Checked and fine
- 3.20 m wide, 1.90 m deep and 30 cm high, with a step of 15 cm and 33 cm deep: comfortable, and two people fit
- The three lit arches fit on it: with their middle 57 cm from the back the largest feet stay 3 cm inside the edge
- Curve, overhang of the stone and plinth are clean; the step follows the curve and does not cut the stage
- White sides with a light grey stone top; it reads as a low white stage
- No moves. Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
