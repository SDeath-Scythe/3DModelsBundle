# Review round 1: citrus-press
Looked at: all 7 pictures, scripts/build.py, item.json, the lever move tested at 5 steps, plus an extra view with the lever down

## Problems
1. (medium) The orange juice is salmon pink, and the glass around it is milky. Evidence: 01, 04_front, 05_side and the extra view; build.py last line before finish (glass alpha .17 in a nearly white colour over #f08a1c). Change: glass alpha about .06 with a colour such as #c9d6d6, and a stronger juice colour such as #f27a00.
2. (low) The head looks like blocks pushed together: two upright joints run down each side, where the front and back blocks are rounded and the side pieces are not. Evidence: 02_closeup_bell, 03_closeup_head; build.py lines 12 to 14. Change: make one rounded block (.064 x .183 x .080) and cut the square hole for the bar through it, or set bevel=0 on the front and back blocks and round only the outer corners.
3. (low) No picture shows the lever down, though that is the one move. Evidence: renders/. Change: add one picture with the lever pulled and the bell on the cone.

## Checked and fine
- Size is real: foot 19 x 29 cm, 73 cm high with the lever up
- The lever comes forward and down to level; the bell goes down 7.4 cm and stops 3 mm above the bowl, over the cone, with no part passing through another
- The toothed bar stays inside its hole and its cap stays above the head
- Glass stands on the foot under the spout of the bowl, with room to take it out
- Bell, ribbed cone and bowl look like steel and read at once as a citrus press
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
