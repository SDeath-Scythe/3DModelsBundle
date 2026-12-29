# Review round 1: office ceiling section with round lights

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes); the reference photos. The changes below were built on a copy outside the repo and measured again. Heights are z above the visible face and front is -y, in metres.

Measured on the current script (the draft was older): 49 parts, 4,436 triangles, 0.28 MB. Both changes are in `_shared/grid.py`.

## Problems

- **LOW: the bulbs float inside their reflectors.**
  - Evidence: `light_bulb_1` and `_2` have a 1.5 mm gap all round to the reflector.
  - Change: in the `light_bulb` line, `.0385` to `.0398` (twice).
- **LOW: the light cans float above their tiles.**
  - Evidence: `light_can_1` and `_2` start 2 mm above the tile and touch nothing.
  - Change: in the `light_can` line, `.016` to `.013` (twice), so they sit in the hole of the tile. All 49 parts hold together after both changes.

## Checked and fine

- 2.40 x 2.40, tiles on a 0.60 grid, visible face at z 0, lights end at 0.0855 above it.
- The outer bars are half width, so two sections side by side make one full bar.
- White tiles, thin metal grid and small round lights: as in the photos.
- No faces of two parts in one plane. No swatches or moves.

Verdict: FIX THEN PASS
