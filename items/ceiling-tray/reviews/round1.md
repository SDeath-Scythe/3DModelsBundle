# Review round 1: ceiling-tray

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own; also the reception pictures. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (53 parts, 8,576 triangles, 0.36 MB).

## Problems

- **MEDIUM: the warm cove light will not show in a browser.** The light strip lies behind the lip (strip top at z = 0.044, lip top at 0.075). From 20,000 test points in the room below, none could see it. The orange glow in the pictures is light bouncing off the paint, and a browser does not work that out, so the cove will be plain white there. The title promises "warm cove light".
  Change: add a thin glowing skin on the room side of `cove_side`: `frame("cove_glow", w2 - .0312, d2 - .0312, .002, .0306, H1 - .0006, glow)` with `glow = mat("light_cove_wash", "#ffe2b8", .8, emit="#ffc27a", estr=.5)`. Then look at it in the viewer and adjust `estr`.

## Checked and fine

3.60 x 3.60, 0.30 deep. The outer edge is flat at z = 0, so four pieces meet without a step. The beams are 0.17 wide and evenly spaced, and end 2 mm from the frame. All 15 downlights sit under the middle of a beam and close against it. The dark beam sides are 0.4 mm inside the beam edge. No faces of different colours closer than 0.3 mm.

Verdict: FIX THEN PASS
