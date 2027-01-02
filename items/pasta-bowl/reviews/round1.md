# Review round 1: pasta-bowl
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, plus an extra close view of the side

## Problems
1. (low) The outline of the well is made of straight pieces. Corners show on both sides of the bowl under the rim, so it looks cut instead of turned. Evidence: 03_closeup_side and extra view, at 12 mm and 27 mm height; _shared/dishes.py, wide_bowl, the points from (.0475, .0030) to (.0860, .0440). Change: run these points through smooth_path(..., 5), and the inside points from (.0850, .0492) to (.0450, .0092) too. The line I = P[14:] then has to start at the new place of the first inside point, (.110, .0528), because pasta-dish uses it for the height of the pasta. Build pasta-dish again afterwards.

## Checked and fine
- 27 cm wide, 5.6 cm high, with a well of 15 cm: right for a pasta bowl
- The rim rises a little to the outside and has a round lip
- It stands flat on its foot ring
- Speckles are not stretched on the rim or in the well
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
