# Review round 1: sofa

Looked at: pictures 01 and 02; `scripts/build.py`; `sofa.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (12 parts, 27,396 triangles, 0.80 MB). It does not look for parts that hang free.

## Problems

- **HIGH: the back hangs in the air, with an open slot under it.**
  - Evidence: the back starts at z 0.380 and the base ends at z 0.295 and at y 0.350, while the back reaches y 0.420. From behind there is an open slot 85 mm high along the whole 1.67 width, and you look through it at the seat cushions (hit at y 0.19). Nothing touches the back: 85 mm to the base, 18 mm to the cushions, 4.5 mm to the arms.
  - Change: take the back down to the base: add one row of points at `z = SEAT - .1445` under the first front row, and use that height for the last row on the rear too. Keep `z0` for the buttons. Make the base as deep as the back: depth `D - .040`, centre y 0.
- **LOW: you can see through beside the arms.**
  - Evidence: 3.5 mm between base and arms and 4.5 mm between back and arms, open from front to back. A straight line at x -0.840 passes through.
  - Change: make base and back 10 mm wider than the space between the arms, so they end inside the arms.

## Checked and fine

- 2.06 x 0.84 x 0.84, seat 0.456 high and 0.61 deep, arms 0.63, legs 0.10. Right for a three seat sofa.
- Buttons sit in their dents on an even diamond pattern. The three cushions are equal, 3 mm apart.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
