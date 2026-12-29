# Review round 1: granite-beam

Looked at: pictures 01, 02 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: both ends are plain dark metal, not stone.**
  - Evidence: the left end in picture 01. The core (`metal_dark`) reaches x -1.20 and 1.20 with no slab over it. The last beam of a row shows it.
  - Change: give the core the granite material `s`.
- **LOW: picture 03 is an old empty one.**
  - Evidence: it was taken before `lift=1.6` was in the script. The camera needs 1.4, so that value is right.
  - Change: take the pictures again, nothing more.

## Checked and fine

- 2.40 x 1.00 x 0.80. Joints 6 mm, the same inside a beam and between two beams.
- Top and bottom slabs stand 1.5 mm proud, so no shared surfaces.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
