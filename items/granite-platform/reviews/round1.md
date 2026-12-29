# Review round 1: granite-platform

Looked at: pictures 01, 02 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: the sides are plain dark metal, not stone.**
  - Evidence: the left side in picture 01. The body (`metal_dark`) reaches x -1.20 and 1.20 with no slab over it, and the last section of a row shows it.
  - Change: give the body the granite material `s`.

## Checked and fine

- 2.40 x 2.40 x 0.80, walking surface at z 0.80. Joints 5 mm, the same between two sections.
- Top slabs lie on the body and stand 10 mm out over the front.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
