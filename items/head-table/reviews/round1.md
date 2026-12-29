# Review round 1: head-table

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `head-table.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 14 parts, 7,552 triangles, 0.31 MB.

## Problems

- **MED: the skirt looks like ribbed sheet, not hanging cloth.**
  - Evidence: the folds are 55 mm apart and at most about 24 mm deep. The red skirt in the photos has wide, deep gathers.
  - Change: `pleat=.055, depth=.021` to `pleat=.085, depth=.045`.
- **MED: there is an open slit between the white sheet and the skirt, and the brown board shows in it.**
  - Evidence: the skirt ends at z 0.744 and the sheet starts at 0.7457. The sheet stops 1 mm inside the table edge while the skirt hangs 0.5 mm outside it. The nearest gap is 2.9 mm, so the skirt floats. Picture 02 shows the brown line.
  - Change: skirt top `H - .006` to `H - .0046`. In `cloth_sheet`, `rounded_rect(2 * X - .002, 2 * Y - .002, .012, 5)` to `rounded_rect(2 * X + .014, 2 * Y + .006, .014, 5, c=(0, -.004))`. The sheet then laps over the skirt on three sides and stays flush at the back. All parts then hold together.

## Checked and fine

- 1.84 x 0.77 x 0.75 (1.92 x 0.82 across the folds after the change). Lowest point 0.0005.
- No faces of two parts in one plane, before or after.
- Chairs: 1.45 clear between the back legs, so three chairs of 0.44 fit side by side. The cloth at the back hangs to 0.61 and the seat top is at 0.4935, so the seats slide under.
- Swatch material `fabric_red` exists. `moves` is empty.

Verdict: FIX THEN PASS
