# Review round 1: leather sofa

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes); the reference photos. The changes below were built on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 34 parts, 30,000 triangles, 0.77 MB, lowest point z 0.0005.

Both problems are in `_shared/leather.py`, so one change fixes the sofa and the armchair.

## Problems

- **MED: the back cushions have sharp thin points at their corners.**
  - Evidence: pictures 01, 05 and 07 show small horns at the top corners. In `y_` the thickness is 0 wherever `|u|^7 + |v|^7` is over 1, so each corner is a flat fin with no thickness. The cushions in the photos have round, full corners.
  - Change: `k = 1 - .075 * (abs(u) * abs(v)) ** 6` to `k = max(abs(u), abs(v)) / max(1e-9, (abs(u) ** 7 + abs(v) ** 7) ** (1 / 7))`, and in the next line `y_(u, v, s)` to `y_(u * k, v * k, s)`. A test picture shows clean round corners, and the buttons stay in place.
- **MED: the back cushions float.**
  - Evidence: the nearest part of the seat is 11 mm away and the back frame is 1.5 mm away. No cushion touches anything but its own buttons.
  - Change: `D / 2 - .1770, SEAT + .200` to `D / 2 - .1750, SEAT + .187`. The cushions then rest on the seat and against the frame.

## Checked and fine

- 1.64 x 0.83 x 0.83, seat at 0.43 to 0.44, arms at 0.62. Right for a two seat sofa.
- Tufted back with two rows of three buttons, padded arm tops, slim chrome legs at the corners: as in the photos.
- The base and the back frame share a side plane, but only inside the arms, where nobody sees it.
- `leather_black` exists. `moves` is empty.

Verdict: FIX THEN PASS
