# Review round 1: facade-crown

Looked at: `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Its pictures were not made yet. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **HIGH: the whole back flickers.**
  - Evidence: the dark core and the five white bands end on the same surface, y 0.020, over about 12.5 m2. The back is seen from the roof and with the viewer's Back button.
  - Change: let the core's back end at y `.010`: give `bow` a value for the back line, `.02` for the bands and `.010` for the core.

## Checked and fine

- 12.40 wide, 1.67 high, middle bends out 1.10. Bands 0.23 with 0.13 gaps, the core holds all five.
- With `lift=3.0` picture 03 will show the item (it needs 1.6).
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
