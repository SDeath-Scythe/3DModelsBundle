# Review round 1: eggs-benedict
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra low view from the back

## Problems
1. (medium) The green leaves look like flat paper cut-outs that hang in the air. They are stacked at even steps up to 45 mm above the plate with gaps between them, have no stems, and some go straight through two tomatoes. Evidence: 03_closeup_leaves, 05_side, extra view from the back; build.py, the leaves line (Z + .002 + .0011 * k); leaves against tomatoes crossing, measured. Change: raise the heap only half as much (.0005 * k), let the outer leaves point down to the plate, curl them more (.35 in place of .14 and .16), add a thin stem of 15 to 20 mm to each, and move the tomatoes at (-.030, .078) and (.046, .060) out to the edge of the heap, where no leaf meets them.

## Checked and fine
- Plate 26 cm, muffins 8 cm, eggs 6 cm, tomatoes 2.3 cm: real sizes
- Muffin, ham, egg and sauce touch each other in the right order
- The two slices of ham do not go into each other
- Sauce runs down over the egg and covers it well
- Text in item.json and the line in pieces.py are correct; no moves

Verdict: FIX THEN PASS
