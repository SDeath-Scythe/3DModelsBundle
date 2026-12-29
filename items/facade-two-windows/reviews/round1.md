# Review round 1: facade-two-windows

Looked at: pictures 03 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: a hairline of light runs all round the two windows.**
  - Evidence: frames stop 1.0 mm short of the grey panel and touch nothing; lines pass at x -0.62 and 0.62 and at z 1.95 and 5.15.
  - Change: in `_shared/facade.py`, `window()`, set `e = -.002` in place of `.001`, so the frame ends 2 mm inside the wall. One change for all window sections.

## Checked and fine

- 4.00 x 6.40, two floors exactly. The panel overlaps the wall by 60 mm on all sides, so nothing shows through there.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
