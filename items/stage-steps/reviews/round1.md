# Review round 1: stage-steps

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `stage-steps.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 22 parts, 3,736 triangles, 0.22 MB.

There are no stage steps in the photos, so they were judged against common ones.

## Problems

- **HIGH: you can see through the steps, between the lower tread and the riser behind it.**
  - Evidence: the lower tread ends at y -0.272 and its carpet at -0.279. The upper riser starts at -0.266. The slot is 6 mm wide in the wood and 13 mm in the carpet, and runs the full width. Pictures 02 and 03 show the floor as a bright line.
  - Change, `riser_{i+1}`: both `(R * i if i else .004)` become `(R - .0300 if i else .004)`, so the upper riser goes down behind the tread.
  - Change, `tread_{i+1}`: size y `G + .012 - .004` to `G + (-.001 if i else .0135)`, and centre y `y0 + G / 2 + .004` to `y0 + (G + (-.001 if i else .0135)) / 2`.
  - Change, `tread_carpet_{i+1}`: size y `G - .026` to `G - (.029 if i else .0136)`, and centre y `y0 + G / 2 + .014` to `y0 + .027 + (G - (.029 if i else .0136)) / 2`.
- **LOW: the top tread sticks out past the back.**
  - Evidence: it reaches y 0.008, while the sides stop at -0.001. The back should stand flat against the stage.
  - Change: the two changes above also end the top tread at -0.001 and its carpet at -0.002.

## Checked and fine

- 0.94 x 0.57 x 1.15. Lowest point 0.0004. Treads 0.28 deep, rises 0.133.
- Height against `stage`: the top step is at 0.267 and the stage at 0.400, one more equal rise.
- The hand rail is 0.79 to 0.86 above the steps and is bolted to the side. Its slope follows the steps.
- After the change all parts touch and no faces of two parts lie in one plane.
- Swatch material `carpet_charcoal` exists. `moves` is empty.

Verdict: FIX THEN PASS
