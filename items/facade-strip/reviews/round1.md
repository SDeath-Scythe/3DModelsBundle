# Review round 1: facade-strip

Looked at: pictures 01, 02 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: the glass strip hangs free, with a hairline of light round it.**
  - Evidence: 0.5 to 1 mm to the grey frame, 4 mm to the wall; a straight line passes at x -0.846 and 0.846 over the full height.
  - Change: call `window` with `-X, X, Z0, Z1` in place of the four `.003` insets, together with `e = -.002` in `_shared/facade.py`, `window()`.

## Checked and fine

- 4.00 x 12.80, four floors exactly. Ends flat.
- 16 equal panes, bars touch the frame.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
