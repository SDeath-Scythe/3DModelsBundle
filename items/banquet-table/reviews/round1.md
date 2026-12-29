# Review round 1: banquet-table

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `banquet-table.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 16 parts, 12,432 triangles, 0.49 MB.

## Problems

- **MED: the skirt looks like a ribbed drum, not hanging cloth.**
  - Evidence: the folds are 55 mm apart and at most about 25 mm deep, all alike. In the photos they are wide, deep gathers that spread towards the floor.
  - Change: in `skirt(...)`, `pleat=.055, depth=.022` to `pleat=.085, depth=.045`.
  - The band must then cover the deeper folds. In `skirt_band`: `(R + .0040, H - .034), (R + .0044, H - .010), (R + .0030, H - .0075)` to `(R + .0074, H - .034), (R + .0076, H - .010), (R + .0062, H - .0075)`.
- **LOW: the skirt and its band do not touch the table.**
  - Evidence: the nearest gap, from the band to `cloth_top`, is 1.24 mm all round.
  - Change: in `cloth_top`, `(R - .0008, H - .022), (R - .0006, H - .004)` to `(R + .0002, H - .022), (R + .0002, H - .004)`. All parts then hold together.

## Checked and fine

- 1.53 across and 0.75 high (1.61 across the folds after the change). Lowest point 0.0005.
- No faces of two parts in one plane, before or after.
- Chairs: the seat top is at 0.4935 and the table is 0.75, so a chair fits up to the skirt. The skirt reaches the floor, so the seat pushes against the cloth, as in the photos.
- Swatch material `fabric_gold` exists. `moves` is empty.

Verdict: FIX THEN PASS
