# Review round 1: arcade-soffit

Looked at: `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Its pictures were not made yet. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **HIGH: pictures 01 and 06 will be empty.**
  - Evidence: worked out from the cameras in the Blender file: both are under the studio floor. `lift` is 1.2; picture 01 needs 1.7 and picture 06 needs 3.4.
  - Change: `lift=3.6`.

## Checked and fine

- 2.40 x 1.40. Boards with 12 mm grooves, half a groove at each edge, so it repeats.
- Light rings and lights touch the boards. They stand 6 mm below the ceiling, the visible face is z 0.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
