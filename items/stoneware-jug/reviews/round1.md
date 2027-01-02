# Review round 1: stoneware-jug
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, plus an extra view from the handle side

## Problems
1. (low) The handle is narrow where it should be wide. It is only 9 mm across, but 15 mm deep away from the jug, so from the side and from above it looks like a thin fin, and the room for fingers is only about 2 cm. Evidence: 05_side, 06_top_down, extra view; build.py line 14, rounded_rect(.0150, .0090), measured y -4.5 to 4.5 mm. Change: swap the two numbers: rounded_rect(.0090, .0150, .0040, 5). The handle is then 15 mm wide and 9 mm thick, and the finger room grows by 3 mm on each side.

## Checked and fine
- 9.4 cm wide and 14.5 cm high: right for a small coffee jug
- Both ends of the handle sit in the wall and do not come through inside
- The spout is open, pinched and smooth, opposite the handle
- Clay band and glaze meet in a clean line; speckles are not stretched
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
