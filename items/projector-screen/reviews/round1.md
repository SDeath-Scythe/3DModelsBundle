# Review round 1: projector-screen

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `projector-screen.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 13 parts, 2,290 triangles, 0.12 MB.

There is no projector screen in the photos, so it was judged against a common pull-down screen.

## Problems

- **LOW: the case is not joined to the screen.**
  - Evidence: the roller ends at x 1.280 and the end cap starts at 1.2852. The case, end caps and brackets hang 5 mm clear of the roller, sheet and bar. It cannot be seen from outside.
  - Change: `cyl("roller", .030, W + .16, (-W / 2 - .08, Y, cz)` to `cyl("roller", .030, W + .172, (-W / 2 - .086, Y, cz)`. The roller then sits 0.8 mm into each cap and all parts hold together.

## Checked and fine

- 2.60 x 0.10 x 1.77. The picture is 2.40 x 1.35, which is 16 to 9, and the texture is 1024 x 576.
- The back is on y = 0. The lower bar stands at z 0.0005 and only the pull loop hangs below, to -0.026.
- The picture faces -y and reads the right way round. Picture, border and sheet are 0.8 mm apart, so they do not flicker.
- The end faces of the case lie 0.2 mm behind the end caps. The caps hide them, so nothing flickers in view.
- No swatches. `moves` is empty.

Verdict: FIX THEN PASS
