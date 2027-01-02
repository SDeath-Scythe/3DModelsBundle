# Review round 1: roof-deck
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra view of four sections laid together

## Problems
1. (medium) Sections laid side by side show a straight seam. Every one of the 12 rows ends at the edge of the section, with a gap and two screws on each side, so a straight line of joints runs across the whole roof every 2.4 m. The text promises staggered joints. Evidence: extra view of four sections; build.py, X always starts and ends at W / 2. Change: only the rows with j = 0 may have a joint at the edge. In the other rows let the boards run to the exact edge (no 1.5 mm gap, no round corner on that end, no screws there), so two neighbours read as one long board. The wood picture should also fit at both edges there: set the uv so that 2.4 m is a whole number of repeats.

## Checked and fine
- 2.4 by 1.8 m, boards 144 mm wide with 6 mm gaps and 25 mm thick: real sizes
- Rows continue at the front and back edge with the same gap
- Screws sit flush, two at each board end
- Grain runs along the boards, is not stretched, and differs from row to row
- Top of the boards is at height 0, as for a floor
- Text in item.json and the line in pieces.py are correct, apart from the seam; no moves

Verdict: FIX THEN PASS
