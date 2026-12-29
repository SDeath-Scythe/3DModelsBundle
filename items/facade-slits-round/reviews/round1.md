# Review round 1: facade-slits-round

Looked at: pictures 01 and 02; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: a hairline of light runs all round the three round top windows.**
  - Evidence: each frame stops 1.0 mm short of the block and touches nothing; lines at x -1.16, -0.74, -0.21, 0.21 and 0.74 pass through.
  - Change: in the `slit_frame` outline use `- .002`, `+ .002`, `- .002`, `+ .002` in place of `+ .001`, `- .001`, `+ .001`, `- .001`. Keep the inner cut.
- **LOW: the white foot band and the grey block share the same surface at both ends and flicker there.**
  - Evidence: at x -2.40 and 2.40 both are at 0.00 mm over a strip 10 mm wide and 160 mm high. This is the open corner of a building.
  - Change: end the foot band at `-P` in place of `-P + .01`.

## Checked and fine

- 4.80 wide, block 8.00 high plus a 0.10 cap, so it rises 1.60 above two floors as the text says.
- Cap and foot band touch the block.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
