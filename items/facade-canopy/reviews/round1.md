# Review round 1: facade-canopy

Looked at: pictures 01, 02 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: the back flickers.**
  - Evidence: grey core and both white boards end on the same surface, y 0.020, over 787 cm2. Picture 07 shows dark lines there.
  - Change: end the core at y `.010` in place of `.02`.

## Checked and fine

- 4.00 wide, the high board rises 0.42 and stands out 0.72. The core reaches into both boards along the whole length.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
