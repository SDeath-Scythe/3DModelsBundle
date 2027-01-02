# Review round 1: dried-stems-vase
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, plus an extra view of the neck from the back

## Problems
1. (medium) Four of the seven stems go through the wall of the neck and come out on the outside, 1 to 2 cm under the lip. Evidence: 03_closeup_neck on the right, and the extra view from the back right; build.py line 12, measured from z .218 to .237, up to 17.6 mm from the middle where the opening is 15 mm. Change: start each stem on the other side from where it leans: p = (-.0075 * cos t, -.0075 * sin t, .1965). Every stem is then within 9 mm of the middle at the lip. Measure again: there must be no crossing.

## Checked and fine
- Vase 9.6 cm wide and 24 cm high, 64 cm with the plumes: right for a side table or shelf
- Seven plumes, full and soft, that read as pampas grass
- The plumes are joined to their stems
- Clay colour and speckles are fine and not stretched
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
