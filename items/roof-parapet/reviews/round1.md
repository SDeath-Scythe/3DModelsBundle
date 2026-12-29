# Review round 1: roof-parapet

Looked at: pictures 02 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: the cap floats over the wall.**
  - Evidence: 1.0 mm open slot under the whole cap; a straight line passes at z 1.000.
  - Change: start the cap at `H` in place of `H + .001`, for both low points.

## Checked and fine

- 2.40 long, 1.00 high plus the cap. Ends flat, so it repeats.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
