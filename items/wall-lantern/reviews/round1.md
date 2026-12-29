# Review round 1: wall-lantern

Looked at: pictures 01, 02 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: picture 03 is empty.**
  - Evidence: it shows only the grey floor. The camera is under the studio floor: `lift` is .6 and this view needs 1.84.
  - Change: `lift=2.1`.

## Checked and fine

- 0.12 x 0.18 x 0.40, back on y 0. Plate, arm and body touch.
- Both lights sit 45 mm inside the tube, one up and one down, as the text says.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
