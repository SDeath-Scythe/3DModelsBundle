# Review round 1: granite-column

Looked at: pictures 02 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: the column does not reach the ground.**
  - Evidence: the slabs start at z 0.003 and the core at z 0.002, so nothing touches the floor. At the top the dark core stands 1 mm above the stone.
  - Change: `zs = [-J / 2, .30, 1.85, H + J / 2]`. The slabs then run from 0 to 3.40 and cover the core.

## Checked and fine

- 1.00 x 1.00 x 3.40. Joints of 6 mm show the dark core, no gap to look through.
- Slabs touch the core on all four sides.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
