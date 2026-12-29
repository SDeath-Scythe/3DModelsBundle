# Review round 1: facade-slits

Looked at: pictures 02 and 07; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: a hairline of light runs all round the three slit windows.**
  - Evidence: each frame stops 1.0 mm short of the block and touches nothing; straight lines at x -1.28, -0.82, -0.23, 0.23, 0.82 and 1.28 pass through the wall.
  - Change: in `_shared/facade.py`, `window()`, set `e = -.002` in place of `.001`, so the frame ends 2 mm inside the wall. One change for all window sections.
- **LOW: the white sill lies 1 mm under the grey foot of each slit and can flicker from far away.**
  - Evidence: sill top z 0.749, foot of the opening z 0.750, both facing up, 248 cm2 per slit.
  - Change: sill centre `z0 - .030` in place of `z0 - .026`.

## Checked and fine

- 4.80 x 0.49 x 6.40, two floors exactly. Side by side and stacked, the ends are flat and meet.
- The sills are fixed in the block, bars and glass touch their frames.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
