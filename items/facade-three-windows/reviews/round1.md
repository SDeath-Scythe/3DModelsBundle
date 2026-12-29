# Review round 1: facade-three-windows

Looked at: pictures 02 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own; the opening move tried in 28 steps. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: the middle window goes into its own frame when it opens.**
  - Evidence: the hinge sits 36 mm behind the front of the sash, so the front top edge swings up to 17 mm into the frame bar. They touch from about 7 degrees on.
  - Change: hinge at y `.114` in place of `.150`. Move the parts forward to match: sash frame y `0` to `.040`, glass y `.020`, handle y `.054`. Tried at every degree from 0 to 28: nothing touches.
- **LOW: closed, the middle window has an open slit all round it.**
  - Evidence: 3.0 mm between sash and frame, and a straight line passes at x -0.278 and 0.277.
  - Change: add a stop behind the sash: `frame("window_2_stop", x0, x1, z0, z1, .039, .157, .188, root, dark())`. With the new hinge the sash and handle clear it.
- **LOW: a hairline of light runs all round the other window frames.**
  - Evidence: 1.0 mm to the wall and to the sill; lines pass at x -1.31 and -0.69.
  - Change: in `_shared/facade.py`, `window()`, set `e = -.002` in place of `.001`, so the frame ends 2 mm inside the wall. One change for all window sections. Use the same `-.002` for `e` of the middle window.
- **LOW: from inside there is an open hollow under each frame.**
  - Evidence: the frame starts 50 mm above the foot of the opening and the sill stops at y 0.12, where the frame begins (picture 03).
  - Change: sill `.28` deep with its centre at y `.06`, so it runs under the frame.

## Checked and fine

- The window swings outwards, the right way, by 28 degrees.
- 4.80 x 3.20, ends flat, so it repeats and stacks.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
