# Review round 1: facade-one-window

Looked at: pictures 03 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: a hairline of light runs all round the window.**
  - Evidence: 1.0 mm to the wall and to the sill; the frame touches nothing, lines pass at x -0.65 and 0.65 and at z 1.00 and 2.35.
  - Change: in `_shared/facade.py`, `window()`, set `e = -.002` in place of `.001`, so the frame ends 2 mm inside the wall. One change for all window sections.
- **LOW: from inside there is an open hollow under the frame.**
  - Evidence: frame starts at z 1.000, the opening at z 0.950, and the sill stops at y 0.12 where the frame begins.
  - Change: sill `.28` deep with its centre at y `.06`.

## Checked and fine

- 2.40 x 3.20, ends flat, so it repeats along a side and stacks.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
