# Review round 1: facade-window

Looked at: pictures 02, 03 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: picture 03 is empty.**
  - Evidence: it shows only the grey floor. The camera is 1.6 m below the wall's foot, under the studio floor.
  - Change: `lift=.8` in `finish`.
- **MEDIUM: the window hangs free, and a bright line shows beside it.**
  - Evidence: 4.0 mm between frame and wall, nothing touches the window. Picture 02 shows the lit wall as a thin cream line down the right side. A straight line passes at x -0.717 and 0.717.
  - Change: call `window` with `-X, X, Z0, Z1` in place of the four `.003` insets, together with `e = -.002` in `_shared/facade.py`, `window()`.

## Checked and fine

- 4.00 x 3.20, ends flat. The grey frame is fixed 10 mm deep in the wall.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
