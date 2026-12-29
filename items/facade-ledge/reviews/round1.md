# Review round 1: facade-ledge

Looked at: pictures 01, 02, 03 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: the back flickers.**
  - Evidence: the grey neck and both white ledges end on the same surface, y 0.020, over 2,395 cm2. Picture 07 already shows black stripes there.
  - Change: draw the neck as `[(.010, .159), (-.12, .148), (-.12, .32), (.010, .32)]`. It then fits between the ledges and ends 10 mm in front of their backs.
- **LOW: a row of ledges has a slot in the grey neck at every joint.**
  - Evidence: the neck is 3 mm short at each end, 6 mm between two sections.
  - Change: with the neck above it no longer meets the ledges on the end faces, so make it the full `-L / 2` to `L / 2`.

## Checked and fine

- 3.00 long, ledges stand out 0.33 and 0.49. The back goes 20 mm into the wall, so no gap there.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
