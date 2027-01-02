# Review round 1: order-counter-end
Looked at: all 7 pictures, scripts/build.py, item.json, and its sizes compared with order-counter. It has no moves

## Problems
1. (medium) The inner corner hangs in the air. Three shelves and the stone top come to a point at x = 0, y = 0 and nothing holds them there; the bottom shelf floats 8 cm above the floor. Evidence: 03_staff_side, 05_side and 07_back; build.py lines 17 and 18. Change: add an oak post at the inner corner, box("post", (.040, .040, H - .0404), (-.0202, -.0202, (H - .0404) / 2), root, o), and end the shelves round it: replace the last point (-.0004, -.0004) by (-.0004, -.0406), (-.0406, -.0406), (-.0406, -.0004) in the order of the outline.
2. (medium) The stone top does not line up with the straight counter. With the ribs and the foot strip lined up, the front edge of the counter top is 72 cm from the back edge, but this one is 71 cm, so there is a 1 cm step at both joints. Evidence: build.py line 18 (R + .010) against order-counter line 17 (D + .020). Change: quarter(R + .020, 48).

## Checked and fine
- Ribs, rib step (5 cm), foot strip and heights match the straight counter
- Ribs, foot strip and shelves touch
- The rounded front is smooth, with no open joints
- Stone and oak look right
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
