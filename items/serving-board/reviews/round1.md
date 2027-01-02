# Review round 1: serving-board
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model

## Problems
1. (low) The wood has broad, blurred brown bands and hardly any fine grain, so the board looks like printed laminate. The two ends show the same long stripes standing upright, where a solid board shows end grain. Evidence: 03_closeup_grain, 05_side, 06_top_down; build.py line 10 (oak, uv=.55 on a board of 30 cm). Change: use uv=.30 for a finer grain. Give the two end faces (x = -L/2 and L/2) a second, slightly darker oak with a uv scale of about .08, so the stripes there are short and fine.

## Checked and fine
- 30 x 17 cm and 3.6 cm thick: right for a cup and a jug
- Both feet stand flat on the floor, and the 13 mm gap under the board is open from front to back
- Edges are softly rounded, with no broken faces
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
