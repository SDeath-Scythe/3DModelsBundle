# Review round 1: facade-sign-band

Looked at: pictures 01, 02, 03 and 05; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: both ends flicker.**
  - Evidence: the white boards go 30 mm into the grey wall, and both end at x -3.20 and 3.20: 30 mm wide strips, 0.00 mm apart, on all ten boards. Picture 05 shows them black. The ends stand out from the sections beside them, so they are seen.
  - Change: start the wall at `y0=Y + .0905`, the back of the boards, in place of `Y + .06`.

## Checked and fine

- 6.40 x 3.20, sign panel 4.60 x 1.70, empty as the text says.
- Panel, edge and fixings hold together and reach the boards.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
